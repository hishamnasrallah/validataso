"""Design system chat component matching Storybook implementation."""

import reflex as rx
from Validata_app.models import ChatMessage
from Validata_app.state import AppState
from Validata_app.components.design_system.button import Button
from Validata_app.components.design_system.chatinput import ChatInput
from Validata_app.components.design_system.icons import ValidataIcon, SidebarMaxIcon
from functools import wraps
import logging

logger = logging.getLogger(__name__)

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logger.info(f"Calling {fn.__name__} with args: {args}, kwargs: {kwargs}")
        return fn(*args, **kwargs)
    return wrapper

def get_chat_message(message: ChatMessage) -> rx.Component:
    """Get individual chat message component with storybook design system styling."""
    return rx.cond(
        # User message (right aligned)
        getattr(message, "role", None) == "user",
        rx.box(
            rx.vstack(
                rx.text("You", size="1", color="white", weight="medium", opacity="0.8"),
                rx.markdown(
                    message.content,
                    color="white",
                ),
                spacing="1",
                align_items="start",
            ),
            background="#1447E6",
            color="white",
            padding="12px 16px",
            border_radius="16px 16px 4px 16px",
            max_width="85%",
            margin_left="auto",
            margin_bottom="12px",
            word_break="break-word",
            overflow_wrap="break-word",
            class_name="chat-message-user",
        ),
        # Assistant message (left aligned)
        rx.box(
            rx.vstack(
                rx.hstack(
                    ValidataIcon.create(width=16, height=16, color="#6A6A7E"),
                    rx.text("Assistant", size="1", color="#6A6A7E", weight="medium"),
                    spacing="1",
                    align_items="center",
                ),
                rx.markdown(
                    message.content,
                    color="#060510",
                ),
                spacing="1",
                align_items="start",
            ),
            background="#F7F7F8",
            color="#060510",
            padding="12px 16px",
            border_radius="16px 16px 16px 4px",
            max_width="85%",
            margin_right="auto",
            margin_bottom="12px",
            word_break="break-word",
            overflow_wrap="break-word",
            class_name="chat-message-assistant",
        ),
    )

def ChatHello(chat_type: str = "chat") -> rx.Component:
    """Chat welcome screen component matching storybook design."""
    return rx.box(
        rx.vstack(
            # Logo section
            rx.box(
                rx.box(
                    ValidataIcon.create(color="#1447E6", width=32, height=32),
                    width="64px",
                    height="64px",
                    background="white",
                    border_radius="16px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    margin="0 auto",
                ),
                width="100%",
                height="64px",
                position="relative",
                margin_bottom="20px",
            ),
            # Title
            rx.heading(
                "What would you like to validate today?" if chat_type == "chat" else "Analysis Chat",
                size="4",
                color="#060510",
                weight="medium",
                text_align="center",
                margin_bottom="8px",
            ),
            # Description
            rx.text(
                "Tell us your survey's purpose, audience, and question types." if chat_type == "chat" else "Type your request to modify this analysis. You can refine insights, add new visualizations, filter data, focus on specific segments, or request recommendations - all from this chat.",
                size="2",
                color="#9999AD",
                text_align="center",
                max_width="400px",
                margin_bottom="24px",
            ),
            # Quick actions (optional)
            rx.cond(
                chat_type == "chat",
                rx.vstack(
                    rx.text("Try asking:", size="1", color="#9999AD", weight="medium"),
                    rx.vstack(
                        rx.text("• Create a customer satisfaction survey", size="1", color="#9999AD"),
                        rx.text("• Build an employee feedback form", size="1", color="#9999AD"),
                        rx.text("• Generate product feedback questions", size="1", color="#9999AD"),
                        spacing="1",
                        align_items="start",
                    ),
                    spacing="2",
                    align_items="center",
                ),
                rx.fragment(),
            ),
            spacing="3",
            align_items="center",
            justify="center",
            width="100%",
            height="100%",
            padding="40px 20px",
        ),
        display="flex",
        align_items="center",
        justify_content="center",
        width="100%",
        height="100%",
        min_height="400px",
    )

@log_call
def Chat(messages=None, chat_type: str = "chat", **kwargs):
    """Main chat component with storybook design system styling."""
    
    # Get chat history from state
    from Validata_app.state.chat_state import ChatState
    
    return rx.box(
        # Chat border/container
        rx.box(
            # Chat inner container
            rx.box(
                # Chat header
                rx.box(
                    rx.hstack(
                        rx.text(
                            "Analysis Chat" if chat_type == "analysis" else "Validata Chat",
                            size="3",
                            weight="medium",
                            color="#060510",
                            class_name="chat-header-title",
                        ),
                        rx.hstack(
                            rx.cond(
                                chat_type == "analysis",
                                Button(
                                    "Suggested Insights",
                                    size="2",
                                    variant="outline",
                                    on_click=lambda: rx.noop(),
                                ),
                                rx.fragment(),
                            ),
                            rx.box(
                                SidebarMaxIcon.create(color="#9999AD", width=16, height=16),
                                cursor="pointer",
                                on_click=lambda: rx.noop(),  # TODO: Implement chat collapse
                                _hover={"color": "#060510"},
                            ),
                            spacing="3",
                            align_items="center",
                        ),
                        width="100%",
                        align_items="center",
                        justify="between",
                    ),
                    padding="16px",
                    border_bottom="1px solid #EDEEEF",
                    class_name="chat-header",
                ),
                
                # Chat body
                rx.box(
                    # Messages or empty state
                    rx.cond(
                        # Check if we have messages (either list or reflex variable)
                        ChatState.chat_history,
                        rx.box(
                            rx.foreach(
                                ChatState.chat_history,
                                lambda message: get_chat_message(message.to(ChatMessage)),
                            ),
                            padding="16px",
                            flex="1",
                            overflow_y="auto",
                            class_name="chat-messages",
                        ),
                        # Empty state
                        ChatHello(chat_type=chat_type),
                    ),
                    flex="1",
                    display="flex",
                    flex_direction="column",
                    overflow_y="auto",
                    class_name="chat-body",
                ),
                
                # Chat input
                ChatInput(),
                
                width="100%",
                height="100%",
                display="flex",
                flex_direction="column",
                background="white",
                border_radius="28px",
                class_name="chat",
            ),
            padding="4px",
            background="#EBEBEF",
            border_radius="32px",
            height="100%",
            class_name="chat-border",
        ),
        width="100%",
        height="100%",
        **kwargs
    ) 