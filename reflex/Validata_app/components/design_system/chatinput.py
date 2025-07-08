"""Design system chat input component matching Storybook implementation."""

import reflex as rx
from Validata_app.state import AppState
from Validata_app.components.design_system.button import Button
from Validata_app.components.design_system.buttonicon import ButtonIcon
from Validata_app.components.design_system.tooltip import Tooltip
from Validata_app.components.design_system.icons import (
    AttachmentIcon, EnterIcon, Thinking1Icon, PlusIcon
)
from functools import wraps
import logging

logger = logging.getLogger(__name__)

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logger.info(f"Calling {fn.__name__} with args: {args}, kwargs: {kwargs}")
        return fn(*args, **kwargs)
    return wrapper


class ChatInputState(AppState):
    """State management for chat input component."""
    
    message: str = ""
    attachments: list[str] = []
    is_thinking: bool = False
    selected_model: str = "default"
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        logger.info("ChatInputState initialized")
        
    def set_message(self, message: str) -> None:
        """Set the current message."""
        logger.info(f"Setting message: {message}")
        self.message = message
        
    def add_attachment(self, filename: str) -> None:
        """Add a file attachment."""
        logger.info(f"Adding attachment: {filename}")
        if filename not in self.attachments:
            self.attachments.append(filename)
        
    def remove_attachment(self, filename: str) -> None:
        """Remove a file attachment."""
        logger.info(f"Removing attachment: {filename}")
        if filename in self.attachments:
            self.attachments.remove(filename)
            
    def toggle_thinking(self) -> None:
        """Toggle thinking mode."""
        logger.info(f"Toggling thinking mode: {not self.is_thinking}")
        self.is_thinking = not self.is_thinking
        
    def set_model(self, model: str) -> None:
        """Set the selected model."""
        logger.info(f"Setting model: {model}")
        self.selected_model = model
        
    def send_message(self) -> None:
        """Send the current message and clear input."""
        logger.info(f"Sending message: {self.message}")
        if self.message.strip():
            # Clear the input after sending
            self.message = ""
            self.attachments = []
            

@log_call
def ChatInput(**kwargs) -> rx.Component:
    """Chat input component with storybook design and functionality."""
    
    return rx.box(
        rx.vstack(
            # Textarea
            rx.text_area(
                placeholder="Type your message here...",
                value=AppState.current_message,
                on_change=AppState.set_current_message,
                on_key_up=lambda key: rx.cond(
                    key == "Enter",
                    AppState.handle_chat_submit,
                    rx.noop()
                ),
                width="100%",
                min_height="60px",
                border_radius="12px",
                border="1px solid #EDEEEF",
                padding="12px",
                background="white",
                resize="none",
                disabled=AppState.processing,
                _placeholder={"color": "#9999AD"},
                class_name="chat-input-textarea",
            ),
            
            # Actions row
            rx.hstack(
                # Left side actions
                rx.hstack(
                    # File attachment button
                    Tooltip(
                        "Attach files",
                        ButtonIcon(
                            icon=AttachmentIcon.create(color="#6A6A7E", width=16, height=16),
                            size="2",
                            variant="secondary",
                            on_click=lambda: rx.noop(),  # TODO: Implement file attachment
                        ),
                    ),
                    
                    # Model selection
                    rx.select(
                        items=rx.cond(
                            AppState.current_ai_provider == "openai",
                            AppState.openai_models,
                            rx.cond(
                                AppState.current_ai_provider == "anthropic",
                                AppState.anthropic_models,
                                rx.cond(
                                    AppState.current_ai_provider == "custom",
                                    AppState.custom_models,
                                    AppState.ollama_models,
                                ),
                            ),
                        ),
                        value=AppState.current_model,
                        on_change=AppState.set_ai_model,
                        size="1",
                        disabled=AppState.processing,
                        width="120px",
                    ),
                    
                    # AI Provider selection  
                    rx.select(
                        items=AppState.available_providers,
                        value=AppState.current_ai_provider,
                        on_change=AppState.set_ai_provider,
                        size="1",
                        disabled=AppState.processing,
                        width="100px",
                    ),
                    
                    # Thinking button
                    Tooltip(
                        "Think before responding",
                        Button(
                            "Thinking",
                            left_icon=Thinking1Icon.create(color="#6A6A7E", width=16, height=16),
                            variant="secondary-outline",
                            size="2",
                            on_click=lambda: rx.noop(),  # TODO: Implement thinking functionality
                        ),
                    ),
                    
                    spacing="2",
                ),
                
                # Send button
                Button(
                    "Send",
                    right_icon=EnterIcon.create(color="#FFFFFF", width=16, height=16),
                    variant="primary",
                    size="2",
                    disabled=rx.cond(
                        AppState.current_message.strip() == "",
                        True,
                        False
                    ),
                    on_click=AppState.handle_chat_submit,
                ),
                
                justify="between",
                width="100%",
            ),
            
            spacing="3",
        ),
        padding="12px",
        background="white",
        border_radius="16px",
        border="1px solid #DFE1E6",
        margin="8px",
        box_shadow="0px 1px 2px rgba(6, 5, 16, 0.04)",
        width="calc(100% - 16px)",
        class_name="chat-input",
    ) 