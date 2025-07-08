"""Design system notification modal component matching Storybook implementation."""

import reflex as rx
from typing import Any, Callable
import logging
from functools import wraps
from .modal import Modal
from .button import Button
from .icons import CloseIcon, AlertIcon
from ...state.notification_state import NotificationState

logger = logging.getLogger(__name__)

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def NotificationModal(is_open: bool = False, on_close: Callable = None, **kwargs) -> rx.Component:
    """Notification modal component matching Storybook design."""
    
    # Use provided on_close or default to NotificationState method
    close_handler = on_close if on_close else NotificationState.close_notifications_panel
    
    return rx.cond(
        is_open,
        rx.box(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.text("Notifications", size="3", weight="bold", color="#060510"),
                    rx.box(
                        CloseIcon.create(width=16, height=16, color="#9999AD"),
                        on_click=close_handler,
                        cursor="pointer",
                        padding="4px",
                        _hover={"background": "#F7F7F8"},
                        border_radius="4px",
                    ),
                    justify="between",
                    width="100%",
                ),
                
                # Notification list
                rx.vstack(
                    rx.foreach(
                        NotificationState.notifications,
                        lambda notification: rx.box(
                            rx.hstack(
                                rx.box(
                                    AlertIcon.create(width=16, height=16, color=notification["color"]),
                                    padding="4px",
                                    border_radius="4px",
                                    background=notification["background"],
                                    border=f"1px solid {notification['border']}",
                                ),
                                rx.vstack(
                                    rx.text(
                                        notification["title"],
                                        size="2",
                                        weight="medium",
                                        color="#060510",
                                    ),
                                    rx.text(
                                        notification["message"],
                                        size="1",
                                        color="#6A6A7E",
                                    ),
                                    align_items="start",
                                    spacing="1",
                                    flex="1",
                                ),
                                rx.text(
                                    "2m ago",  # TODO: Format timestamp
                                    size="1",
                                    color="#9999AD",
                                ),
                                align_items="start",
                                spacing="3",
                                width="100%",
                            ),
                            padding="12px",
                            border_radius="8px",
                            border="1px solid #EDEEEF",
                            background="white",
                            _hover={"background": "#F7F7F8"},
                            cursor="pointer",
                            width="100%",
                        ),
                    ),
                    spacing="2",
                    width="100%",
                ),
                
                # Footer actions
                rx.hstack(
                    Button(
                        "Mark all as read",
                        variant="secondary-outline",
                        size="2",
                        on_click=NotificationState.mark_all_as_read,
                    ),
                    Button(
                        "Clear all",
                        variant="secondary-outline",
                        size="2",
                        on_click=NotificationState.clear_all_notifications,
                    ),
                    justify="between",
                    width="100%",
                ),
                
                spacing="4",
                width="100%",
            ),
            background="white",
            border="1px solid #EDEEEF",
            border_radius="12px",
            padding="16px",
            width="320px",
            max_height="400px",
            overflow_y="auto",
            box_shadow="0px 8px 24px rgba(6, 5, 16, 0.12)",
            z_index="1000",
        ),
        rx.fragment(),
    ) 