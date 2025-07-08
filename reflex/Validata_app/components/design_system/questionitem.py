import reflex as rx
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def QuestionItem(class_name: str = "question-item", **kwargs):
    return rx.box(
        rx.box(
            rx.text("Question"),
            class_name=""
        ),
        class_name=class_name,
        **kwargs
    ) 