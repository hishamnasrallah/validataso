import reflex as rx
import logging
from functools import wraps
from typing import Optional, Any, List
from ...models import ChatMessage
from ...state import ChatState
from .icons import AttachmentIcon, AiIcon, ValidataIcon

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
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
        ),
        # Assistant message (left aligned)
        rx.box(
            rx.vstack(
                rx.text("Assistant", size="1", color="#6A6A7E", weight="medium"),
                rx.markdown(
                    message.content,
                    color="#060510",
                ),
                spacing="1",
                align_items="start",
            ),
            background="#f7f7f8",
            color="#060510",
            padding="12px 16px",
            border_radius="16px 16px 16px 4px",
            max_width="85%",
            margin_right="auto",
            margin_bottom="12px",
            word_break="break-word",
            overflow_wrap="break-word",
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
            # Analysis examples
            rx.cond(
                chat_type == "analysis",
                rx.vstack(
                    rx.box(
                        height="1px",
                        background="#edeef2",
                        width="100%",
                        margin="24px 0",
                    ),
                    rx.text(
                        "For example:",
                        size="2",
                        color="#060510",
                        weight="medium",
                        margin_bottom="8px",
                    ),
                    rx.vstack(
                        rx.button(
                            "Add a breakdown of responses by age group",
                            variant="outline",
                            size="1",
                            color_scheme="gray",
                            margin_bottom="8px",
                        ),
                        rx.button(
                            "Filter results to show only remote workers",
                            variant="outline",
                            size="1",
                            color_scheme="gray",
                            margin_bottom="8px",
                        ),
                        rx.button(
                            "Show correlation between job satisfaction and tenure",
                            variant="outline",
                            size="1",
                            color_scheme="gray",
                            margin_bottom="8px",
                        ),
                        spacing="2",
                    ),
                    spacing="2",
                ),
                rx.box(),
            ),
            spacing="2",
            align_items="center",
        ),
        display="flex",
        flex_direction="column",
        align_items="center",
        justify_content="center",
        flex="1",
        padding="32px",
    )

def ChatInput() -> rx.Component:
    """Chat input component with storybook features."""
    return rx.box(
        rx.vstack(
            # Textarea
            rx.text_area(
                placeholder="Type your message here...",
                value=ChatState.current_message,
                on_change=ChatState.set_current_message,
                on_key_up=ChatState.handle_keyup,
                width="100%",
                min_height="60px",
                border_radius="12px",
                border="1px solid #EDEEEF",
                padding="12px",
                background="white",
                resize="none",
                disabled=ChatState.processing,
                style={"outline": "none", "box-shadow": "none"},
            ),
            # Actions row
            rx.hstack(
                # Left side actions
                rx.hstack(
                    # File attachment button
                    rx.button(
                        AttachmentIcon.create(color="#6A6A7E", width=16, height=16),
                        variant="outline",
                        size="1",
                        color_scheme="gray",
                        on_click=lambda: rx.noop(),  # File upload functionality
                    ),
                    # Model selection
                    rx.select(
                        ["GPT-4", "GPT-3.5", "Claude", "Ollama"],
                        value="GPT-4",
                        size="1",
                        disabled=ChatState.processing,
                    ),
                    # Thinking button
                    rx.button(
                        rx.hstack(
                            AiIcon.create(color="#6A6A7E", width=16, height=16),
                            rx.text("Thinking", size="1"),
                            spacing="1",
                            align_items="center",
                        ),
                        variant="outline",
                        size="1",
                        color_scheme="gray",
                        on_click=lambda: rx.noop(),  # Thinking functionality
                    ),
                    spacing="2",
                ),
                # Send button
                rx.button(
                    "Send ➤",
                    variant="solid",
                    size="1",
                    color_scheme="blue",
                    disabled=ChatState.processing | (ChatState.current_message == ""),
                    on_click=ChatState.handle_chat_submit,
                ),
                justify="between",
                width="100%",
            ),
            spacing="3",
        ),
        padding="12px",
        background="white",
        border_radius="12px",
        border="1px solid #EDEEEF",
        margin="8px",
    )

@log_call
def Chat(messages=None, chat_type: str = "chat", **kwargs):
    """Storybook-style Chat component with proper styling and features."""
    logging.info(f"Rendering storybook Chat component type={chat_type}")
    
    return rx.box(
        # Chat border wrapper
        rx.box(
            # Chat container
            rx.box(
                # Chat header
                rx.box(
                    rx.hstack(
                        rx.heading(
                            "Validata Chat" if chat_type == "chat" else "Analysis Chat",
                            size="3",
                            color="#060510",
                            weight="medium",
                        ),
                        rx.hstack(
                            rx.cond(
                                chat_type == "analysis",
                                rx.button(
                                    "Suggested Insights",
                                    variant="outline",
                                    size="1",
                                    color_scheme="gray",
                                ),
                                rx.box(),
                            ),
                            rx.text("🔍", size="4"),
                            spacing="3",
                        ),
                        justify="between",
                        width="100%",
                    ),
                    padding="16px",
                    border_bottom="1px solid #EDEEEF",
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
                        ),
                        # Empty state
                        ChatHello(chat_type=chat_type),
                    ),
                    flex="1",
                    display="flex",
                    flex_direction="column",
                    overflow_y="auto",
                ),
                # Chat input
                ChatInput(),
                width="100%",
                height="100%",
                display="flex",
                flex_direction="column",
                background="white",
                border_radius="28px",
            ),
            padding="4px",
            background="#ebebef",
            border_radius="32px",
            height="100%",
        ),
        width="100%",
        height="100%",
        **kwargs
    ) 