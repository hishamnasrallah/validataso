"""Design system upgrade info component matching Storybook implementation."""

import reflex as rx
from typing import Any, Callable, Optional
import logging
from functools import wraps
from .button import Button
from .icons import UpgradeIcon

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

UPGRADE_ICON_SVG = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="black" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'

logger = logging.getLogger(__name__)

@rx.memo
def UpgradeInfo(**kwargs) -> rx.Component:
    """Upgrade info component matching Storybook design."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                UpgradeIcon.create(width=16, height=16, color="#9999AD"),
                rx.text("Upgrade", size="2", color="#6A6A7E", flex="1"),
                spacing="2",
                align_items="center",
                width="100%",
            ),
            rx.text(
                "Get access to advanced features and unlimited surveys",
                size="1",
                color="#9999AD",
                text_align="left",
                line_height="1.4",
            ),
            Button(
                "Upgrade",
                variant="primary",
                size="2",
                width="100%",
            ),
            spacing="2",
            width="100%",
        ),
        padding="12px",
        background="#F7F7F8",
        border="1px solid #EDEEEF",
        border_radius="12px",
        margin_bottom="12px",
        class_name="upgradeInfo",
        **kwargs
    ) 