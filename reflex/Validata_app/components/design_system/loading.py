import reflex as rx
from typing import Optional

def Loading(size: Optional[str] = "md", class_name: str = "", **kwargs) -> rx.Component:
    size_map = {
        "xs": "1",
        "sm": "1",
        "md": "2",
        "lg": "3",
        "xl": "3",
    }
    spinner_size = size_map.get(size, "2")
    return rx.box(
        rx.spinner(size=spinner_size, color=rx.color("blue", 8)),
        class_name=f"loading loading-{size} flex items-center justify-center {class_name}".strip(),
        data_size=size,
        **kwargs
    ) 