"""ChatState class for AppState."""

import time
from typing import ClassVar

import reflex as rx
from pydantic import ValidationError
from reflex.event import EventSpec

from surveychat_app.models import ChatMessage, SurveyQuestion, serialize_chat_message
from surveychat_app.state import AppState

DEBOUNCE_TIME = 0.3


class ChatState(AppState):
    """Provides chat state for the app."""

    chat_history: list[ChatMessage] = []  # noqa: RUF012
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
    def clear_chat_history(self) -> EventSpec:
        """Empty the chat history and clear the current message."""
        return rx.set_value("chat_history", [])

    @rx.event
    def handle_keyup(self, key: str) -> EventSpec:
        """Handle keyboard events in the chat interface."""
        if key == "Enter" and not self.processing:
            return ChatState.handle_chat_submit
        return

    @rx.event
    def handle_chat_submit(self) -> EventSpec:
        """Handle chat message submission with debouncing and validation."""
        try:
            # Check if message is empty or whitespace only
            if not self.current_message or not self.current_message.strip():
                self.current_message = ""  # Clear whitespace
                return

            # Prevent double submission when already processing
            if self.processing:
                return

            # Check debounce timing (300ms debounce)
            current_time = time.time()
            if current_time - self.send_debounce_time < DEBOUNCE_TIME:
                return

            # Update debounce time
            self.send_debounce_time = current_time

            # Store message and clear input immediately for instant feel
            message_to_send = self.current_message.strip()
            self.current_message = ""

            # Add user message to chat history immediately
            self.add_message("user", message_to_send)

            # Set processing state and typing indicator
            self.processing = True
            self.show_typing_indicator = True
            # Process AI response synchronously for now to fix UI sync
            return self._process_ai_response_sync(message_to_send)

        except Exception as e:
            self.log_error(f"Error in handle_chat_submit: {e!s}")
            self.processing = False
            self.show_typing_indicator = False
            self.add_message("assistant", f"❌ Error processing message: {e!s}")
