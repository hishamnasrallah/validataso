import reflex as rx
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)

class ChatInputState(rx.State):
    message: str = ""
    attachments: List[str] = []
    is_thinking: bool = False
    selected_model: str = "default"
    
    @rx.event
    def set_message(self, value: str):
        logger.info(f"Setting message: {value}")
        self.message = value
    
    @rx.event
    def add_attachment(self, file_name: str):
        logger.info(f"Adding attachment: {file_name}")
        self.attachments.append(file_name)
    
    @rx.event
    def remove_attachment(self, file_name: str):
        logger.info(f"Removing attachment: {file_name}")
        if file_name in self.attachments:
            self.attachments.remove(file_name)
    
    @rx.event
    def toggle_thinking(self):
        logger.info("Toggling thinking mode")
        self.is_thinking = not self.is_thinking
    
    @rx.event
    def set_model(self, model: str):
        logger.info(f"Setting model: {model}")
        self.selected_model = model
    
    @rx.event
    def send_message(self):
        logger.info(f"Sending message: {self.message}")
        if self.message.strip():
            # Here you would typically send the message to the chat system
            logger.info("Message sent successfully")
            self.message = ""
            self.attachments = []

def ChatInput(
    placeholder: str = "Type your message here...",
    on_send: Optional[any] = None,
    on_attachment: Optional[any] = None,
    on_thinking_toggle: Optional[any] = None,
    on_model_change: Optional[any] = None,
    disabled: bool = False,
    **kwargs
) -> rx.Component:
    """ChatInput component for chat functionality."""
    state = ChatInputState
    
    return rx.box(
        rx.text_area(
            placeholder=placeholder,
            value=state.message,
            on_change=state.set_message,
            disabled=disabled,
            border="none",
            padding="0",
            color="#6A6A7E",
            font_family="Inter",
            font_size="14px",
            font_weight="500",
            line_height="20px",
            letter_spacing="-0.28px",
            resize="none",
            min_height="52px",
            max_height="110px",
            height="auto",
            overflow_y="auto",
            width="100%",
            white_space="nowrap",
            _focus={"outline": "none", "border": "none"},
            _placeholder={"color": "#9999AD"},
            **kwargs
        ),
        rx.hstack(
            rx.hstack(
                rx.button(
                    "📎",
                    size="2",
                    on_click=lambda _: state.add_attachment("file.txt") if on_attachment is None else on_attachment(),
                    variant="ghost"
                ),
                rx.select(
                    ["default", "gpt-4", "claude-3", "gemini"],
                    value=state.selected_model,
                    on_change=state.set_model if on_model_change is None else on_model_change,
                    size="2"
                ),
                rx.button(
                    "🤔 Thinking",
                    variant="outline",
                    size="2",
                    on_click=lambda _: state.toggle_thinking() if on_thinking_toggle is None else on_thinking_toggle(),
                    bg=rx.cond(state.is_thinking, "blue.100", "transparent")
                ),
                spacing="2"
            ),
            rx.button(
                "Send ↵",
                variant="solid",
                size="2",
                disabled=rx.cond(state.message.strip() == "", True, False),
                on_click=lambda _: state.send_message() if on_send is None else on_send(),
            ),
            justify="between",
            padding_top="12px",
            spacing="3"
        ),
        box_shadow="0px 1px 2px 0px rgba(6, 5, 16, 0.04)",
        border_radius="16px",
        border="1px solid #DFE1E6",
        width="calc(100% - 16px)",
        background="white",
        padding="12px",
        class_name="chat-input"
    ) 