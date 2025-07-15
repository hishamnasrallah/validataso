import reflex as rx
from typing import Any
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def SummaryItem(active: bool, color: str, count: int, max_number: int, class_name: str = "", **kwargs) -> rx.Component:
    return rx.box(
        rx.box(f"{count} / {max_number}"),
        class_name=class_name,
        **kwargs
    ) 