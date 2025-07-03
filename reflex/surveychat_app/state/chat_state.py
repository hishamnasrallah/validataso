"""ChatState class for AppState."""

from typing import ClassVar

import reflex as rx
from pydantic import ValidationError
from reflex.event import EventSpec

from surveychat_app.models import ChatMessage, SurveyQuestion, serialize_chat_message
from surveychat_app.state.debug_state import DebugState

DEBOUNCE_TIME = 0.3


class ChatState(DebugState):
    """Provides chat state for the app."""

    chat_history: ClassVar[list[ChatMessage]] = []
    current_message: str = ""
    processing: bool = False
    send_debounce_time: float = 0.0
    last_ai_response_time: float = 0.0
    show_typing_indicator: bool = False
    streaming_active: bool = False
    current_stream_content: str = ""
    stream_buffer: ClassVar[list[str]] = []
    stream_message_id: str = ""
    stream_start_time: float = 0.0
    stream_token_count: int = 0
    stream_error_count: int = 0

    def add_message(
        self,
        role: str,
        content: str,
        message_type: str = "text",
        question_data: dict | None = None,
    ) -> None:
        """Add a message to chat history."""
        try:
            message = ChatMessage(
                role=role,
                content=content,
                message_type=message_type,
                question_data=question_data or {},
            )
            self.chat_history.append(serialize_chat_message(message))
            self.log_debug(f"Added {role} message: {content[:100]}...")
        except ValidationError as e:
            self.log_error(f"Validation error adding message: {e!s}")
        except (TypeError, ValueError) as e:
            self.log_error(f"Serialization error adding message: {e!s}")

    @rx.event
    def set_current_message(self, message: str) -> EventSpec:
        """Set the current message being typed."""
        return rx.set_value("current_message", message)

    @rx.event
    def submit_chat_message(self) -> EventSpec:
        """Add user message, set flags, and initiate AI response."""
        return rx.set_value("current_message", "")

    @rx.event
    def clear_chat_history(self) -> EventSpec:
        """Empty the chat history and clear the current message."""
        return rx.set_value("chat_history", [])

    def add_questions_to_chat(self, questions: SurveyQuestion | None) -> None:
        """Add questions to chat with proper UI formatting."""
        try:
            if not questions:
                return

            for question in questions:
                question_data = {
                    "id": question.id,
                    "question_text": question.question_text,
                    "question_type": question.question_type,
                    "required": question.required,
                    "description": getattr(question, "description", ""),
                    "options": getattr(question, "options", []),
                    "min_value": getattr(question, "min_value", None),
                    "max_value": getattr(question, "max_value", None),
                }

                self.add_message(
                    role="assistant",
                    content=question.question_text,
                    message_type="question",
                    question_data=question_data,
                )

            # Add summary message
            summary_msg = f"📋 {len(questions)} questions ready for your survey"
            self.add_message(
                role="assistant",
                content=summary_msg,
                message_type="question_summary",
                question_data={"total_questions": len(questions)},
            )

            self.log_info(f"Added {len(questions)!s} questions to chat")
            self._trigger_ui_refresh()
        except ValidationError as e:
            self.log_error(f"Validation error adding questions to chat: {e!s}")
        except (TypeError, ValueError) as e:
            self.log_error(f"Serialization error adding questions to chat: {e!s}")
