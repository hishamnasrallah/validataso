import reflex as rx
from typing import Any, Callable, Optional
import logging
from functools import wraps
from .button import Button

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def Integration(integration_icon: Any, integration_name: str, integration_description: str, on_click: Optional[Callable[[], Any]] = None, class_name: str = "", **kwargs) -> rx.Component:
    def handle_click():
        if on_click:
            on_click()
        return rx.noop()
    return rx.box(
        rx.box(
            rx.box(integration_icon, class_name="integration-icon"),
            Button(variant="secondary-outline", size="xs", children="Connect"),
            class_name="integration-header flex items-center justify-between"
        ),
        rx.box(integration_name, class_name="integration-name mt-3"),
        rx.box(integration_description, class_name="integration-description mt-1"),
        class_name=f"integration p-3 relative {class_name}".strip(),
        on_click=handle_click,
        **kwargs
    ) 