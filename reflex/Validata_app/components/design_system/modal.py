import reflex as rx
from typing import Any, Callable, Optional
from .icons import CloseIcon

def Modal(
    children: Any = None,
    open: bool = False,
    on_close: Optional[Callable] = None,
    title: str = "",
    right_item: Any = None,
    class_name: str = "",
    **props
) -> rx.Component:
    def handle_close():
        if on_close:
            on_close()
        return rx.noop()
    
    return rx.cond(
        open,
        rx.box(
        rx.box(
            rx.text(title, class_name="modal-header-title"),
            rx.box(
                right_item,
                rx.button(CloseIcon.create(), class_name="modal-header-close", on_click=handle_close),
                class_name="flex items-center gap-2"
            ),
            class_name="bg-[#fff] modal-header p-[20px] flex justify-between items-center"
        ),
        rx.box(children, class_name="modal-content"),
        class_name=f"modal {class_name}",
        **props
        ),
        rx.fragment()  # else condition when modal is closed
    ) 