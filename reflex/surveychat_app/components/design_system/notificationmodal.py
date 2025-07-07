import reflex as rx
from typing import Any, Callable
import logging
from functools import wraps
from .modal import Modal
from .button import Button

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def NotificationModal(is_open: bool = False,on_close: Callable[[], Any] = None,class_name: str = "",**kwargs) -> rx.Component:
    def handle_close():
        if on_close:
            on_close()
        return rx.noop()
    def handle_mark_all_read():
        return rx.noop()
    return Modal(
        title="Notifications",
        open=is_open,
        on_close=handle_close,
        right_item=Button(size="xs", on_click=handle_mark_all_read, children="Mark all as read"),
        children=rx.box(
            rx.text("No notifications yet."),
            class_name="p-4"
        ),
        class_name=class_name,
        **kwargs
    ) 