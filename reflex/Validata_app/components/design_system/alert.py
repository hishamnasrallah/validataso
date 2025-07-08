import reflex as rx
from enum import Enum
from typing import Any, Optional

class AlertVariant(str, Enum):
    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"


def get_alert_classes(variant: AlertVariant) -> str:
    classes = {
        AlertVariant.INFO: "alert-info bg-blue-50 text-blue-900 border-blue-200",
        AlertVariant.SUCCESS: "alert-success bg-green-50 text-green-900 border-green-200",
        AlertVariant.WARNING: "alert-warning bg-yellow-50 text-yellow-900 border-yellow-200",
        AlertVariant.ERROR: "alert-error bg-red-50 text-red-900 border-red-200",
    }
    return classes.get(variant, classes[AlertVariant.INFO])


def Alert(
    children: Any,
    variant: AlertVariant = AlertVariant.INFO,
    class_name: str = "",
    **kwargs
) -> rx.Component:
    all_classes = f"alert {get_alert_classes(variant)} {class_name}".strip()
    return rx.box(
        children,
        class_name=all_classes,
        **kwargs
    ) 