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
def Chat(messages=None, class_name: str = "chat", **kwargs):
    return rx.box(f"Chat: {messages if messages is not None else []}", class_name=class_name, **kwargs) 