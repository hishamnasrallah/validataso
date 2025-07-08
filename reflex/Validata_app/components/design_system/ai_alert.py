import reflex as rx
from typing import Literal
import logging
logger = logging.getLogger(__name__)
class AiAlert(rx.Component):
    type: Literal["warning", "default"] = "default"
    name: str = ""
    text: str = ""
    link: str = ""
    def get_alert_classes(self) -> str:
        base_classes = "flex gap-2 p-4 border items-start m-2 aialert"
        if self.type == "warning":
            return f"{base_classes} bg-[#FFF2F2] aialert rounded-[20px] border-[#FFC9CA]"
        return f"{base_classes} bg-transparent aialert rounded-[20px]"
    def handle_close(self):
        logger.info(f"AiAlert handle_close called for {self.name}")
        return rx.noop()
    def render(self) -> rx.Component:
        logger.info(f"AiAlert render: type={self.type}, name={self.name}, text={self.text}, link={self.link}")
        return rx.box(
            rx.hstack(
                rx.box(
                    rx.box(
                        dangerously_set_inner_html='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z" fill="#A50319" if self.type == "warning" else "#060510"/></svg>',
                        class_name="w-4 h-4"
                    ),
                    class_name="flex-shrink-0 py-1"
                ),
                rx.vstack(
                    rx.text(
                        self.name,
                        class_name=f"text-base font-medium mb-1 {'text-[#A50319]' if self.type == 'warning' else 'text-[#060510]'}"
                    ),
                    rx.text(
                        self.text,
                        class_name="text-sm text-[#6A6A7E]"
                    ),
                    rx.cond(
                        self.link != "",
                        rx.link(
                            rx.hstack(
                                rx.text("Visit provider", class_name="text-underline"),
                                rx.box(
                                    dangerously_set_inner_html='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M10 6L8.59 7.41L13.17 12l-4.58 4.59L10 18l6-6-6-6z" fill="#9999ad"/></svg>',
                                    class_name="w-4 h-4"
                                )
                            ),
                            href=self.link,
                            target="_blank",
                            rel="noopener noreferrer",
                            class_name="flex items-center gap-2 mt-2 text-sm font-medium underline hover:no-underline transition-all duration-200 text-[#060510]"
                        )
                    ),
                    align_items="start",
                    flex="1"
                ),
                rx.button(
                    rx.box(
                        dangerously_set_inner_html='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z" fill="#9999ad"/></svg>',
                        class_name="w-4 h-4"
                    ),
                    on_click=self.handle_close
                ),
                align_items="start",
                gap="2"
            ),
            class_name=self.get_alert_classes()
        ) 