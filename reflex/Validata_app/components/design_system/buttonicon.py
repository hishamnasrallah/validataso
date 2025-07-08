import reflex as rx
from typing import Any, Callable
from enum import Enum
import logging
from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        logging.info(f"{fn.__name__} called args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

class ButtonIconSize(Enum):
    XS = "xs"
    SM = "sm"
    MD = "md"

class ButtonIconVariant(Enum):
    PRIMARY = "primary"
    SECONDARY = "secondary"
    DESTRUCTIVE = "destructive"

def get_size_classes(size: ButtonIconSize) -> str:
    size_map = {
        ButtonIconSize.XS: "w-6 h-6",
        ButtonIconSize.SM: "w-8 h-8",
        ButtonIconSize.MD: "w-9 h-9",
    }
    return size_map.get(size, "w-9 h-9")

def get_variant_classes(variant: ButtonIconVariant) -> str:
    variant_map = {
        ButtonIconVariant.PRIMARY: "bg-gray-900",
        ButtonIconVariant.SECONDARY: "bg-gray-100",
        ButtonIconVariant.DESTRUCTIVE: "bg-red-500",
    }
    return variant_map.get(variant, "bg-gray-900")

@log_call
def ButtonIcon(icon: Any,on_click: Callable[[], Any],disabled: bool = False,variant: ButtonIconVariant = ButtonIconVariant.PRIMARY,size: ButtonIconSize = ButtonIconSize.MD,destructive: bool = False,class_name: str = "",**kwargs) -> rx.Component:
    size_classes = get_size_classes(size)
    variant_classes = get_variant_classes(variant)
    if destructive:
        variant_classes = get_variant_classes(ButtonIconVariant.DESTRUCTIVE)
    all_classes = f"button-icon {size_classes} flex items-center justify-center rounded-full {variant_classes} {class_name}".strip()
    return rx.button(
        icon,
        on_click=on_click,
        disabled=disabled,
        class_name=all_classes,
        **kwargs
    ) 