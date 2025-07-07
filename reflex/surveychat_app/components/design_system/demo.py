import reflex as rx
from . import Button, ButtonSize, ButtonVariant, Alert, AlertVariant, Avatar, Badge, BadgeVariant, CopyButton, Loading, Tooltip, ButtonIcon, ButtonIconSize, ButtonIconVariant, Input, Checkbox, Tab, TabSize, Toast, ToastVariant
import logging

def design_system_demo() -> rx.Component:
    logging.info("Rendering design system demo page")
    return rx.vstack(
        rx.heading("Design System Demo", size="6"),
        rx.text("All components below are rendered using the Reflex design system integration."),
        rx.divider(),
        rx.heading("Buttons", size="4"),
        rx.hstack(*[
            Button(f"{variant.value.title()} {size.value.upper()}", size=size, variant=variant)
            for variant in ButtonVariant for size in ButtonSize
        ], spacing="2"),
        rx.divider(),
        rx.heading("Button Icons", size="4"),
        rx.hstack(*[
            ButtonIcon(rx.text("+"), lambda: rx.noop(), size=size, variant=variant)
            for variant in ButtonIconVariant for size in ButtonIconSize
        ], spacing="2"),
        rx.divider(),
        rx.heading("Tabs", size="4"),
        rx.hstack(*[
            Tab(f"Tab {size.value.upper()}", size=size, on_click=lambda: rx.noop())
            for size in TabSize
        ], spacing="2"),
        rx.hstack(
            Tab("Tab with Number", number=5, on_click=lambda: rx.noop()),
            Tab("Active Tab", active=True, on_click=lambda: rx.noop()),
            Tab("Disabled Tab", disabled=True, on_click=lambda: rx.noop()),
            spacing="2"
        ),
        rx.divider(),
        rx.heading("Toasts", size="4"),
        rx.vstack(*[
            Toast(f"{variant.value.title()} Toast", variant=variant, description=f"This is a {variant.value} toast message", on_close=lambda: rx.noop())
            for variant in ToastVariant
        ], spacing="2"),
        rx.divider(),
        rx.heading("Alerts", size="4"),
        rx.vstack(*[
            Alert(f"This is an {variant.value} alert!", variant=variant)
            for variant in AlertVariant
        ], spacing="2"),
        rx.divider(),
        rx.heading("Avatars", size="4"),
        rx.hstack(
            Avatar(src="https://i.pravatar.cc/100", size="md"),
            Avatar(fallback="AB", size="md"),
            Avatar(size="md"),
            spacing="2"
        ),
        rx.divider(),
        rx.heading("Badges", size="4"),
        rx.hstack(*[
            Badge(variant.value.title(), variant=variant)
            for variant in BadgeVariant
        ], spacing="2"),
        rx.divider(),
        rx.heading("CopyButton", size="4"),
        CopyButton(text="Copy this text!", children="Copy Me"),
        rx.divider(),
        rx.heading("Loading", size="4"),
        rx.hstack(*[
            Loading(size=size.value) for size in ButtonSize
        ], spacing="2"),
        rx.divider(),
        rx.heading("Tooltip", size="4"),
        Tooltip(content="This is a tooltip!", children=Button("Hover me", variant=ButtonVariant.PRIMARY)),
        rx.divider(),
        rx.heading("FileUpload (BROKEN in Reflex)", size="4", color="red"),
        rx.text("FileUpload component has Reflex framework limitations"),
        rx.divider(),
        rx.heading("Input", size="4"),
        Input(label="Test Input", placeholder="Enter text..."),
        rx.divider(),
        rx.heading("Checkbox", size="4"),
        Checkbox(label="Test Checkbox"),
        rx.divider(),
        rx.heading("Modal", size="4"),
        rx.text("Modal component available"),
        rx.divider(),
        rx.heading("SelectModelAi", size="4"),
        rx.text("SelectModelAi component available"),
        spacing="4",
        padding="4"
    ) 