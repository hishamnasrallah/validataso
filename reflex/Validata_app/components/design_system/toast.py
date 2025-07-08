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

class ToastVariant(Enum):
    SUCCESS = "success"
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"

def get_icon_for_variant(variant: ToastVariant) -> Any:
    if variant == ToastVariant.SUCCESS:
        return rx.text("✓", class_name="w-4 h-4 drop-shadow-[0_2px_8px_rgba(0,166,62,0.25)] text-green-500")
    elif variant == ToastVariant.ERROR:
        return rx.text("⚠", class_name="w-4 h-4 drop-shadow-[0_2px_8px_rgba(200,0,22,0.25)] text-red-500")
    elif variant == ToastVariant.WARNING:
        return rx.text("⚠", class_name="w-4 h-4 drop-shadow-[0_2px_8px_rgba(244,142,47,0.25)] text-orange-500")
    elif variant == ToastVariant.INFO:
        return rx.text("ℹ", class_name="w-4 h-4 drop-shadow-[0_2px_8px_rgba(21,93,252,0.25)] text-blue-500")
    else:
        return rx.text("✓", class_name="w-4 h-4 text-green-500")

@log_call
def Toast(title: str,variant: ToastVariant = ToastVariant.SUCCESS,description: Optional[str] = None,on_close: Optional[Callable[[], Any]] = None,class_name: str = "",**kwargs) -> rx.Component:
    icon = get_icon_for_variant(variant)
    variant_class = f"toast-{variant.value}"
    all_classes = f"toast {variant_class} {class_name}".strip()
    def handle_close():
        if on_close:
            on_close()
        return rx.noop()
    return rx.box(
        rx.box(
            rx.box(
                rx.box(icon, class_name="toast-icon"),
                rx.box(
                    rx.text(title, class_name="toast-title"),
                    rx.cond(
                        description,
                        rx.text(description, class_name="toast-description"),
                        rx.fragment()
                    ),
                    class_name="toast-text-wrap"
                ),
                class_name="toast-icon-content"
            ),
            rx.cond(
                on_close is not None,
                rx.box(
                    rx.button(
                        rx.box(
                            rx.box(
                                dangerously_set_inner_html='<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 4L4 12M4 4L12 12" stroke="#9999ad" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
                                class_name="w-4 h-4"
                            ),
                            class_name="toast-close-icon"
                        ),
                        on_click=handle_close,
                        class_name="toast-close-button",
                        aria_label="Close toast"
                    ),
                    class_name="toast-close-wrapper"
                ),
                rx.fragment()
            ),
            class_name="toast-content"
        ),
        class_name=all_classes,
        **kwargs
    ) 