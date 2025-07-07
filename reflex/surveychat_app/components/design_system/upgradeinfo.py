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

UPGRADE_ICON_SVG = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="black" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'

@log_call
def UpgradeInfo(on_click: Optional[Callable[[], Any]] = None, class_name: str = "", **kwargs) -> rx.Component:
    def handle_click():
        if on_click:
            on_click()
        return rx.noop()
    return rx.box(
        rx.box(
            rx.text("Upgrade to Validata+", class_name="upgradeInfo-text"),
            rx.text("and get", class_name="upgradeInfo-text-gray"),
            rx.text("Unlimited Reports", class_name="upgradeInfo-text-gradient"),
            class_name="mb-[60px] text-xs text-[#9999AD] upgradeInfo-text"
        ),
        Button(size="xs", left_icon=rx.box(dangerously_set_inner_html=UPGRADE_ICON_SVG), children="Upgrade"),
        class_name=f"p-4 rounded-xl overflow-hidden cursor-pointer upgradeInfo {class_name}".strip(),
        on_click=handle_click,
        **kwargs
    ) 