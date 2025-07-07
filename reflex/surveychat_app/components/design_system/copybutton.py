import reflex as rx
from typing import Any, Optional
import logging

class CopyButtonState(rx.State):
    copied: bool = False
    def do_copy(self, text: str):
        logging.info(f"CopyButtonState.do_copy: copying text: {text}")
        rx.window_clipboard_write(text)
        self.copied = True
        logging.info("CopyButtonState.do_copy: set copied=True")
        rx.set_timeout(self.reset_copied, 1000)
    def reset_copied(self):
        logging.info("CopyButtonState.reset_copied: set copied=False")
        self.copied = False

def CopyButton(
    text: str,
    children: Optional[Any] = None,
    class_name: str = "",
    size: Optional[str] = None,
    **kwargs
) -> rx.Component:
    state = CopyButtonState
    base_classes = "copy-button inline-flex items-center gap-2 px-3 py-2 rounded-lg"
    copied_classes = rx.cond(state.copied, "copied", "")
    all_classes = f"{base_classes} {copied_classes} {class_name}".strip()
    button_kwargs = {k: v for k, v in kwargs.items() if k != 'size'}
    # Render children/label if provided, else default to 'Copy'
    label = rx.cond(state.copied, "Copied!", children if children is not None else "Copy")
    return rx.button(
        rx.box(
            rx.text(
                label,
                class_name="copy-button-text-copy",
                style={"opacity": rx.cond(state.copied, "0", "1"), "position": rx.cond(state.copied, "absolute", "static")}
            ),
            rx.text(
                "Copied!",
                class_name="copy-button-text-copied",
                style={"opacity": rx.cond(state.copied, "1", "0"), "position": rx.cond(state.copied, "static", "absolute")}
            ),
            class_name="copy-button-text"
        ),
        rx.box(
            rx.text("📋", class_name="copy-button-icon-copy", style={"opacity": rx.cond(state.copied, "0", "1")}),
            rx.text("✓", class_name="copy-button-icon-copied", style={"opacity": rx.cond(state.copied, "1", "0")}),
            class_name="copy-button-icon"
        ),
        on_click=lambda: state.do_copy(text),
        class_name=all_classes,
        **button_kwargs
    ) 