import reflex as rx
import logging
from functools import wraps
from typing import Optional, Any
from ...models import ChatMessage
from ...state import ChatState

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

def get_chat_message(message: ChatMessage) -> rx.Component:
    """Get individual chat message component with design system styling."""
    return rx.cond(
        # User message (right aligned)
        getattr(message, "role", None) == "user",
        rx.hstack(
            rx.spacer(),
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
                background=rx.color("blue", 9),
                color="white",
                padding="0.75rem 1rem",
                border_radius="16px 16px 4px 16px",
                max_width="85%",
                position="relative",
                word_break="break-word",
                overflow_wrap="break-word",
            ),
            width="100%",
            max_width="100%",
            align_items="end",
        ),
        # Assistant message (left aligned)
        rx.hstack(
            rx.box(
                rx.vstack(
                    rx.text("Assistant", size="1", color=rx.color("gray", 11), weight="medium"),
                    rx.markdown(
                        message.content,
                        color=rx.color("gray", 12),
                    ),
                    spacing="1",
                    align_items="start",
                ),
                background=rx.color("gray", 3),
                color=rx.color("gray", 12),
                padding="0.75rem 1rem",
                border_radius="16px 16px 16px 4px",
                max_width="85%",
                position="relative",
                word_break="break-word",
                overflow_wrap="break-word",
            ),
            rx.spacer(),
            width="100%",
            max_width="100%",
            align_items="end",
        ),
    )

@log_call
def Chat(messages=None, class_name: str = "chat", **kwargs):
    """Design system Chat component with proper styling and input integration."""
    logging.info("Rendering design system Chat component")
    
    return rx.vstack(
        rx.box(
            rx.scroll_area(
                rx.cond(
                    ChatState.chat_history,
                    rx.vstack(
                        rx.foreach(
                            iterable=ChatState.chat_history,
                            render_fn=lambda message: get_chat_message(message.to(ChatMessage)),
                        ),
                        spacing="3",
                        width="100%",
                        padding="0.5rem",
                        max_width="100%",
                    ),
                    # Empty state when no messages
                    rx.vstack(
                        rx.icon("message-circle", size=48, color=rx.color("gray", 8)),
                        rx.text(
                            "Start a conversation",
                            size="4",
                            color=rx.color("gray", 9),
                            weight="medium",
                        ),
                        rx.text(
                            "Type a message below to begin creating your survey",
                            size="2",
                            color=rx.color("gray", 8),
                        ),
                        spacing="3",
                        align_items="center",
                        padding="3rem 1rem",
                    ),
                ),
                type="auto",
                scrollbars="vertical",
                style={"height": "100%"},
            ),
            border=f"1px solid {rx.color('gray', 6)}",
            border_radius="12px",
            background=rx.color("gray", 1),
            flex="1",
            min_height="400px",
            overflow="hidden",
            width="100%",
            max_width="100%",
        ),
        # Use basic text area with design system styling
        rx.vstack(
            rx.text_area(
                placeholder="Type your message here... (Press Enter to send)",
                value=ChatState.current_message,
                on_change=ChatState.set_current_message,
                on_key_up=ChatState.handle_keyup,
                width="100%",
                min_height="60px",
                border_radius="12px",
                border=f"1px solid {rx.color('gray', 6)}",
                padding="0.75rem",
                background=rx.color("gray", 1),
                resize="none",
                disabled=ChatState.processing,
                auto_focus=True,
            ),
            rx.hstack(
                rx.text(
                    rx.cond(
                        ChatState.processing,
                        "Processing...",
                        "Press Enter to send",
                    ),
                    size="1",
                    color=rx.color("gray", 9),
                ),
                rx.spacer(),
                rx.cond(
                    ChatState.processing,
                    rx.spinner(size="1"),
                    rx.text(""),
                ),
                width="100%",
                align_items="center",
                spacing="2",
            ),
            width="100%",
            spacing="1",
        ),
        spacing="3",
        width="100%",
        height="100%",
        class_name=class_name,
        **kwargs
    ) 