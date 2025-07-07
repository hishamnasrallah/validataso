import reflex as rx
from typing import Optional, Callable
from functools import wraps
from .icons import CheckIcon

def log_io(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        print(f"\033[92mCheckbox call: {f.__name__} args={args} kwargs={kwargs}\033[0m")
        result = f(*args, **kwargs)
        print(f"\033[94mCheckbox result: {result}\033[0m")
        return result
    return wrapper

@log_io
def Checkbox(
    checked: bool = False,
    variant: str = "default",
    value: Optional[str] = None,
    on_change: Optional[Callable] = None,
    disabled: bool = False,
    class_name: str = "",
    **props
) -> rx.Component:
    def handle_change(val):
        print(f"Checkbox changed: {val}")
        if on_change:
            on_change(val)
        return rx.noop()
    icon = CheckIcon.create(color="#fff", width=16, height=16) if variant != "indeterminate" else rx.box("-", class_name="checkbox-icon")
    return rx.box(
        rx.box(
            icon,
            class_name=f"checkbox-container w-4 h-4 {'checkbox-container-checked' if checked else ''}"
        ),
        rx.input(
            type="checkbox",
            id="checkbox",
            checked=checked,
            value=value,
            on_change=handle_change,
            disabled=disabled
        ),
        class_name=f"checkbox {'indeterminate' if variant == 'indeterminate' else ''} {'disabled' if disabled else ''} {class_name}"
    ) 