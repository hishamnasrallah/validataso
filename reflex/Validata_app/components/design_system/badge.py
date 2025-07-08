import reflex as rx
from enum import Enum
from typing import Any

class BadgeVariant(str, Enum):
    DEFAULT = "default"
    SUCCESS = "success"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    OUTLINE = "outline"

def get_badge_classes(variant: BadgeVariant) -> str:
    classes = {
        BadgeVariant.DEFAULT: "badge-default bg-gray-100 text-gray-900 border-gray-200",
        BadgeVariant.SUCCESS: "badge-success bg-green-100 text-green-900 border-green-200",
        BadgeVariant.INFO: "badge-info bg-blue-100 text-blue-900 border-blue-200",
        BadgeVariant.WARNING: "badge-warning bg-yellow-100 text-yellow-900 border-yellow-200",
        BadgeVariant.ERROR: "badge-error bg-red-100 text-red-900 border-red-200",
        BadgeVariant.OUTLINE: "badge-outline border border-gray-300 text-gray-900 bg-transparent",
    }
    return classes.get(variant, classes[BadgeVariant.DEFAULT])

def Badge(
    children: Any,
    variant: BadgeVariant = BadgeVariant.DEFAULT,
    class_name: str = "",
    **kwargs
) -> rx.Component:
    all_classes = f"badge inline-flex items-center px-2 py-0.5 rounded-full font-medium text-xs {get_badge_classes(variant)} {class_name}".strip()
    return rx.box(children, class_name=all_classes, **kwargs) 