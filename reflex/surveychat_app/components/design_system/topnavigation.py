import reflex as rx
from .button import Button
from .invitebutton import InviteButton
import logging

def TopNavigation():
    logging.info("TopNavigation render")
    return rx.box(
        rx.hstack(
            rx.box(
                Button(
                    left_icon=rx.box("+"),
                    variant="secondary-outline",
                    on_click=lambda: rx.noop(),
                    children=["Add question manually"],
                ),
                class_name="top-navigation-left"
            ),
            rx.box(
                rx.hstack(
                    InviteButton(text="Invite", on_click=lambda: rx.noop()),
                    Button(
                        variant="primary",
                        left_icon=rx.box("icon"),
                        on_click=lambda: rx.noop(),
                        children=["Publish"],
                    ),
                    class_name="flex items-center gap-2"
                ),
                class_name="top-navigation-right flex items-center gap-2"
            ),
            class_name="top-navigation bg-[#fff] p-4 flex justify-between items-center"
        ),
        class_name="top-navigation"
    ) 