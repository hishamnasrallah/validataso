import reflex as rx
from typing import Any, Callable, Optional
from enum import Enum
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

class TabSize(Enum):
    SM = "sm"
    MD = "md"

def get_size_classes(size: TabSize) -> str:
    size_map = {
        TabSize.SM: "tab-sm gap-1.5 px-2 py-1",
        TabSize.MD: "tab-md gap-2 px-2 py-1.5",
    }
    return size_map.get(size, "tab-md gap-2 px-2 py-1.5")

@log_call
def Tab(label: str,size: TabSize = TabSize.MD,number: Optional[int] = None,disabled: bool = False,active: bool = False,on_click: Optional[Callable[[], Any]] = None,icon: Optional[Any] = None,class_name: str = "",**kwargs) -> rx.Component:
    size_classes = get_size_classes(size)
    disabled_class = "tab-disabled" if disabled else ""
    all_classes = f"tab {size_classes} flex items-center rounded-lg justify-center {disabled_class} {class_name}".strip()
    def handle_click():
        if not disabled and on_click:
            on_click()
        return rx.noop()
    return rx.box(
        rx.cond(
            icon,
            rx.box(icon, class_name="tab-icon"),
            rx.fragment()
        ),
        rx.text(label, class_name="tab-label text-sm leading-5 font-medium text-[#060510]"),
        rx.cond(
            number is not None,
            rx.box(str(number), class_name="tab-number bg-[#fff] aspect-square"),
            rx.fragment()
        ),
        on_click=handle_click,
        class_name=all_classes,
        role="tab",
        tab_index=-1 if disabled else 0,
        aria_selected=active,
        aria_disabled=disabled,
        **kwargs
    ) 