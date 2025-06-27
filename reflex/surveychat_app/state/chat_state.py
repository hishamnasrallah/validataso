"""ChatState class for AppState."""

import reflex as rx

from surveychat_app.models import ChatMessage, SurveyQuestion


class ChatState:
    """Provides chat state for the app."""

    chat_history: list[ChatMessage] = []
    current_message: str = ""
    processing: bool = False
    send_debounce_time: float = 0.0  # Prevent rapid submissions
    last_ai_response_time: float = 0.0
    show_typing_indicator: bool = False
    streaming_active: bool = False
    current_stream_content: str = ""
    stream_buffer: list[str] = []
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
            self.chat_history.append(message)
            self.log_debug(f"Added {role} message: {content[:100]}...")
        except Exception as e:
            self.log_error(f"Error adding message: {e | str}")

    def set_current_message(self, message: str) -> None:
        """Set the current message being typed."""
        self.current_message = message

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

            self.log_info(f"Added {len(questions)} questions to chat")
            self._trigger_ui_refresh()

        except Exception as e:
            self.log_error(f"Error adding questions to chat: {e | str}")
