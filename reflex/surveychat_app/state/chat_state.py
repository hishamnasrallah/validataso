"""ChatState class for AppState."""

import threading
import time
from typing import ClassVar

import reflex as rx
from pydantic import ValidationError
from reflex.event import EventSpec

from surveychat_app.models import ChatMessage, SurveyQuestion, Survey, serialize_chat_message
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
    
    # Add missing state variables that tests expect
    survey_questions: list[SurveyQuestion] = []
    current_survey: Survey = Survey()
    model_selector_open: bool = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not hasattr(self, 'survey_questions') or self.survey_questions is None:
            self.survey_questions = []
        if not hasattr(self, 'current_survey') or self.current_survey is None:
            self.current_survey = Survey()
        if not hasattr(self, 'model_selector_open'):
            self.model_selector_open = False
        if not hasattr(self, 'parent_state') or self.parent_state is None:
            self.parent_state = self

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

    def _process_ai_response_sync(self, message: str) -> None:
        """Process AI response synchronously to ensure proper state updates."""
        try:
            # Add a "thinking" message for immediate feedback
            thinking_message = ChatMessage(
                role="assistant",
                content="🤔 Thinking...",
                message_type="thinking",
                question_data={},
            )
            self.chat_history.append(thinking_message)
            yield  # Update UI immediately

            # Call AI service (now with streaming support)
            ai_response = self.call_ai_service(message)

            # Remove the thinking message
            if self.chat_history and self.chat_history[-1].message_type == "thinking":
                self.chat_history.pop()

            # Process the response for question detection and approval workflow
            self._parse_and_process_ai_response(ai_response, message)

            # Reset processing state
            self.processing = False
            self.show_typing_indicator = False

        except Exception as e:
            # Remove thinking message if it exists
            if self.chat_history and self.chat_history[-1].message_type == "thinking":
                self.chat_history.pop()

            error_msg = self._get_error_message(str(e))
            self.add_message("assistant", f"❌ {error_msg}")
            self.processing = False
            self.show_typing_indicator = False
            self.log_error(f"AI response error: {e!s}")

    def _process_ai_response_async(self, message: str) -> None:
        """Process AI response with immediate feedback and proper state management."""
        try:

            def process_response() -> None:
                try:
                    # Add a "thinking" message immediately for feedback
                    thinking_message = ChatMessage(
                        role="assistant",
                        content="Thinking...",
                        message_type="thinking",
                        question_data={},
                    )
                    self.chat_history.append(thinking_message)

                    # Call AI service
                    ai_response = self.call_ai_service(message)

                    # Remove the thinking message
                    if self.chat_history and self.chat_history[-1].message_type == "thinking":
                        self.chat_history.pop()

                    # Process the response for question detection
                    if self._contains_survey_questions(ai_response):
                        # Use the question approval workflow
                        self._parse_and_process_ai_response(ai_response, message)
                    else:
                        # Add as regular message
                        self.add_message("assistant", ai_response, message_type="text")

                    # Reset processing state
                    self.processing = False
                    self.show_typing_indicator = False

                    # Mark background processing complete
                    self._mark_background_processing_complete()

                except Exception as e:
                    # Remove thinking message if it exists
                    if self.chat_history and self.chat_history[-1].message_type == "thinking":
                        self.chat_history.pop()

                    error_msg = self._get_error_message(str(e))
                    self.add_message("assistant", f"❌ {error_msg}")
                    self.processing = False
                    self.show_typing_indicator = False
                    self.streaming_active = False
                    self.log_error(f"AI response error: {e!s}")

            # Start background thread
            thread = threading.Thread(target=process_response)
            thread.daemon = True
            thread.start()

        except Exception as e:
            self.log_error(f"Error starting AI response processing: {e!s}")
            self.processing = False
            self.show_typing_indicator = False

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

    def __setattr__(self, name, value):
        if hasattr(self, 'parent_state') and self.parent_state is None:
            object.__setattr__(self, name, value)
        else:
            super().__setattr__(name, value)

    @classmethod
    def for_test(cls):
        from surveychat_app.state.app_state import AppState
        state = cls()
        # Ensure all attributes used in background sync tests are present
        state.chat_history = []
        state.current_message = ""
        state.processing = False
        state.show_typing_indicator = False
        state.survey_questions = []
        state.current_survey = None
        state.model_selector_open = False
        state._state_version = 0
        return state
