import reflex as rx
from typing import Any, Callable
import logging
from functools import wraps
from .avatar import Avatar
from .modal import Modal
from .copybutton import CopyButton

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

class InviteButton(rx.Component):
    text: str = "Invite"
    on_click: Callable[[], Any] = None
    class_name: str = ""
    open: bool = False
    def handle_click(self):
        if self.on_click:
            self.on_click()
        self.open = not self.open
        return rx.noop()
    def handle_modal_close(self):
        self.open = False
        return rx.noop()
    def render(self) -> rx.Component:
        logging.info(f"InviteButton render: text={self.text}, open={self.open}")
        return rx.box(
            rx.button(
                rx.box(
                    Avatar(size="24", letter="M", color="green", type_="rounded"),
                    Avatar(size="24", letter="K", color="purple", type_="rounded"),
                    class_name="invite-button-avatar p-1"
                ),
                rx.box(
                    self.text,
                    class_name="px-2 invite-button-text"
                ),
                class_name="invite-button flex items-center",
                on_click=self.handle_click
            ),
            Modal(
                open=self.open,
                on_close=self.handle_modal_close,
                title="Invite to collaborate",
                right_item=CopyButton(text="Share link", size="xs"),
                children=rx.box(
                    rx.heading("Invite"),
                    rx.heading("Invite"),
                    class_name=""
                )
            ),
            class_name=self.class_name
        ) 