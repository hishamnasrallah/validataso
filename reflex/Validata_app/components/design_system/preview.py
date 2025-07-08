import reflex as rx
from .sidebar import Sidebar
from .topnavigation import TopNavigation
from .chat import Chat
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

@log_call
def Preview(class_name: str = "preview", **kwargs):
    return rx.box(
        Sidebar(),
        rx.box(
            TopNavigation(),
            rx.box(
                rx.box(
                    rx.box(
                        rx.text("Page name"),
                        rx.text("One Question Per Page"),
                        class_name="flex justify-between items-center"
                    ),
                    class_name="p-4 rounded-xl bg-[#f7f7f8]",
                    style={"flex": 1}
                ),
                Chat(messages=[]),
                class_name="flex"
            ),
        ),
        class_name=class_name,
        **kwargs
    ) 