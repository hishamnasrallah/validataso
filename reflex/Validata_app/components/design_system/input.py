import reflex as rx
from typing import Optional, Callable
from functools import wraps
import uuid

def log_io(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        print(f"\033[92mInput call: {f.__name__} args={args} kwargs={kwargs}\033[0m")
        result = f(*args, **kwargs)
        print(f"\033[94mInput result: {result}\033[0m")
        return result
    return wrapper

@log_io
def Input(
    label: Optional[str] = None,
    required: bool = False,
    optionalText: Optional[str] = "(Optional)",
    tooltipText: Optional[str] = "Prototype",
    placeholder: Optional[str] = "Enter text...",
    value: Optional[str] = "",
    type: str = "text",
    showLeftIcon: bool = False,
    showRightIcon: bool = False,
    isPassword: bool = False,
    hintText: Optional[str] = None,
    disabled: bool = False,
    error: bool = False,
    size: str = "md",
    class_name: str = "",
    on_change: Optional[Callable] = None,
    on_focus: Optional[Callable] = None,
    on_blur: Optional[Callable] = None,
    **props
) -> rx.Component:
    size_map = {"sm": "h-8 text-sm", "md": "h-9 text-sm", "lg": "h-10 text-base"}
    container_class = f"w-full {class_name} flex gap-2 items-start"
    input_class = f"w-full {size_map.get(size, 'h-9 text-sm')} px-3 py-2 bg-white border border-[#DFE1E6] rounded-xl text-[#060510] placeholder-[#999AAD] focus:outline-none focus:ring-2 focus:ring-[#155DFC] focus:border-[#155DFC] disabled:bg-gray-50 disabled:text-gray-400 disabled:cursor-not-allowed {'border-red-500 focus:ring-red-500 focus:border-red-500' if error else ''} {'pl-10' if showLeftIcon else ''} {'pr-10' if showRightIcon or isPassword else ''} shadow-sm".replace('  ',' ').strip()
    showPassword = False
    input_id = str(uuid.uuid4())
    def handle_input_change(val):
        print(f"Input changed: {val}")
        if on_change:
            on_change(val)
        return rx.noop()
    def handle_focus():
        print("Input focus")
        if on_focus:
            on_focus()
        return rx.noop()
    def handle_blur():
        print("Input blur")
        if on_blur:
            on_blur()
        return rx.noop()
    input_type = "text" if (isPassword and showPassword) else ("password" if isPassword else type)
    label_el = rx.cond(label is not None, rx.box(
        rx.text(label, class_name="text-sm font-medium text-[#060510]"),
        rx.cond(required, rx.text("*", class_name="text-[#155DFC] text-sm font-medium"), rx.cond(optionalText, rx.text(optionalText, class_name="text-[#6A6A7E] text-sm ml-2"), None)),
        rx.cond(tooltipText, rx.box(rx.text("i", class_name="ml-2 cursor-help text-[#B8BAC5]")), None),
        class_name="flex items-center gap-0.5 mb-1"
    ), None)
    left_icon = rx.cond(showLeftIcon, rx.box("+", class_name="absolute left-3 top-1/2 -translate-y-1/2 text-[#999AAD]"), None)
    right_icon = rx.cond(isPassword, rx.box("👁", class_name="absolute right-3 top-1/2 -translate-y-1/2 text-[#999AAD]"), rx.cond(showRightIcon, rx.box("+", class_name="absolute right-3 top-1/2 -translate-y-1/2 text-[#999AAD]"), None))
    input_el = rx.box(
        left_icon,
        rx.input(
            id=input_id,
            type=input_type,
            value=value,
            placeholder=placeholder,
            disabled=disabled,
            class_name=input_class,
            on_change=handle_input_change,
            on_focus=handle_focus,
            on_blur=handle_blur,
            **props
        ),
        right_icon,
        class_name="relative"
    )
    hint_el = rx.cond(hintText, rx.box(rx.text("i", class_name="w-4 h-4 text-[#B8BAC5]"), rx.text(hintText, class_name="text-sm text-[#6A6A7E]"), class_name="flex items-center gap-1 mt-1"), None)
    return rx.box(
        label_el,
        input_el,
        hint_el,
        class_name=container_class
    ) 