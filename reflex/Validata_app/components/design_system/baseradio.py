import reflex as rx
from typing import Any, Callable
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def BaseRadio(value: str,checked: bool,disabled: bool = False,on_change: Callable[[str], Any] = None,class_name: str = "",**kwargs) -> rx.Component:
    def handle_change():
        if on_change and not disabled:
            on_change(value)
        return rx.noop()
    return rx.box(
        rx.input(
            type_="radio",
            checked=checked,
            on_change=handle_change,
            disabled=disabled,
            class_name="base-radio-input"
        ),
        rx.box(class_name="base-radio-circle"),
        class_name=f"base-radio {class_name}".strip(),
        **kwargs
    ) 