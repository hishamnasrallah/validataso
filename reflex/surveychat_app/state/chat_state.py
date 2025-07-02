"""ChatState class for AppState."""

import time
from typing import ClassVar

import reflex as rx
from reflex.event import EventSpec

from surveychat_app.models import ChatMessage, SurveyQuestion, serialize_chat_message
from surveychat_app.state.debug_state import DebugState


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
        except Exception as e:
            self.log_error(f"Error adding message: {e!s}")

    @classmethod
    def set_current_message(cls, message: str) -> EventSpec:
        """Set the current message being typed."""
        return rx.set_value("current_message", message)

    @classmethod
    def submit_chat_message(cls) -> EventSpec:
        """Handle chat message submission with debouncing and validation."""

        @rx.event
        def handler() -> None:
            try:
                if cls.processing:
                    return

                current_msg = getattr(cls, "current_message", "")
                if isinstance(current_msg, rx.Var):
                    return

                message_to_send = current_msg.strip()
                if not message_to_send:
                    cls.current_message = ""
                    return

                now = time.time()
                if now - cls.send_debounce_time < 0.3:
                    return

                cls.send_debounce_time = now
                cls.current_message = ""
                cls.add_message("user", message_to_send)
                cls.processing = True
                cls.show_typing_indicator = True

                # Process AI response synchronously for now to fix UI sync
                # return cls._process_ai_response_sync(message_to_send)

            except Exception as e:
                cls.processing = False
                cls.show_typing_indicator = False
                cls.log_error(f"Error in handle_chat_submit: {e!s}")
                msg = f"❌ Error processing message: {e!s}"
                cls.add_message("assistant", msg)

        return handler

    @classmethod
    def clear_chat_history(cls):
        """Empty the chat history and clear the current message."""
        return rx.set_value("chat_history", [])

    def add_questions_to_chat(self, questions: SurveyQuestion | None) -> None:
        """Add questions to chat with proper UI formatting."""
        try:
            if not questions:
                return

            # Add individual question messages to chat for approval UI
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

        except Exception as e:
            self.log_error(f"Error adding questions to chat: {e!s}")
