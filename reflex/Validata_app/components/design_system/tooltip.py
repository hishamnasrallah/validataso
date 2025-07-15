import reflex as rx
from typing import Any, Optional

def Tooltip(
    content: str,
    children: Any,
    placement: str = "top",
    class_name: str = "",
    **kwargs
) -> rx.Component:
    placement_classes = {
        "top": "tooltip-top",
        "bottom": "tooltip-bottom", 
        "left": "tooltip-left",
        "right": "tooltip-right"
    }
    placement_class = placement_classes.get(placement, "tooltip-top")
    base_classes = f"tooltip {placement_class}"
    all_classes = f"{base_classes} {class_name}".strip()
    
    return rx.box(
        children,
        rx.box(
            content,
            class_name="tooltip-item",
            style={
                "position": "absolute",
                "background-color": "rgba(18, 18, 23, 0.70)",
                "color": "white",
                "font-size": "12px",
                "font-weight": "500",
                "line-height": "20px",
                "letter-spacing": "-0.24px",
                "backdrop-filter": "blur(4px)",
                "padding": "8px 12px",
                "border-radius": "6px",
                "z-index": "1000",
                "white-space": "nowrap"
            }
        ),
        class_name=all_classes,
        style={"position": "relative", "display": "inline-block"},
        **kwargs
    ) 