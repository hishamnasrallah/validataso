import reflex as rx
from typing import Any, Callable, Optional
import logging
from functools import wraps
from .badge import Badge
from .button import Button
from .buttonicon import ButtonIcon

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

VECTOR10_SVG = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="black" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DOTS_HORIZONTAL_SVG = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2C11.3137 2 14 4.68629 14 8C14 11.3137 11.3137 14 8 14C4.68629 14 2 11.3137 2 8C2 4.68629 4.68629 2 8 2Z" stroke="black" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/></svg>'

@log_call
def DashboardItem(name: str = "Demo project", description: Optional[str] = None, is_rename: bool = False, title: Optional[str] = None, on_title_change: Optional[Callable[[str], Any]] = None, class_name: str = "", **kwargs) -> rx.Component:
    title_val = title if title is not None else name
    def handle_title_change(new_title):
        if on_title_change:
            on_title_change(new_title)
        return rx.noop()
    return rx.box(
        rx.box(
            Badge(type_="outline", size="xs", color="green", children="Active"),
            Badge(type_="outline", size="xs", color="blue", children="Demo project"),
            class_name="px-5 pt-5 pb-4 gap-2 flex items-center"
        ),
        rx.box(
            rx.input(value=title_val, on_change=handle_title_change) if is_rename else rx.heading(title_val, class_name="text-base text-[#060510]"),
            rx.text(description or "A demo survey showcasing the complete survey creation experience.", class_name="mt-1 text-sm text-[#6A6A7E]"),
            class_name="px-5 pb-3"
        ),
        rx.box(
            rx.box(
                Button(variant="tertiary", left_icon=rx.box(dangerously_set_inner_html=VECTOR10_SVG), children="No responses"),
                class_name="flex gap-2"
            ),
            rx.box(
                ButtonIcon(icon=rx.box(dangerously_set_inner_html=DOTS_HORIZONTAL_SVG), on_click=rx.noop()),
                class_name=""
            ),
            class_name="px-4 pb-5 flex gap-2 items-center justify-between"
        ),
        class_name=f"dashboardItem rounded-2xl bg-[#fff] {class_name}".strip(),
        **kwargs
    ) 