import reflex as rx
import logging
from typing import Optional, Callable
from functools import wraps
from .button import Button

logger = logging.getLogger(__name__)

def log_component_creation(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Creating UpgradeInfo component with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        logger.info(f"UpgradeInfo component created successfully")
        return result
    return wrapper

class UpgradeInfo(rx.Component):
    on_click: rx.Var[Optional[Callable]] = None
    
    def __init__(self, on_click: Optional[Callable] = None, **kwargs):
        super().__init__(on_click=on_click, **kwargs)
        logger.info(f"Creating UpgradeInfo component with on_click={on_click}")
    
    def handle_click(self):
        logger.info("UpgradeInfo clicked")
        if self.on_click:
            self.on_click()
    
    def render(self) -> rx.Component:
        logger.info("Rendering UpgradeInfo component")
        
        return rx.box(
            rx.text(
                "Upgrade to Validata+",
                rx.br(),
                rx.span(
                    "and get",
                    class_name="upgradeInfo-text-gray"
                ),
                " ",
                rx.span(
                    "Unlimited Reports",
                    class_name="upgradeInfo-text-gradient"
                ),
                mb="60px",
                font_size="13px",
                class_name="upgradeInfo-text"
            ),
            Button(
                "Upgrade",
                size="xs",
                left_icon=rx.box(
                    dangerously_set_inner_html='<svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 1L15 8L8 15L1 8L8 1Z" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 5V11" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M5 8H11" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
                    width="16px",
                    height="16px"
                )
            ),
            p="16px",
            border_radius="12px",
            overflow="hidden",
            cursor="pointer",
            class_name="upgradeInfo",
            on_click=self.handle_click
        )

UpgradeInfo.create = log_component_creation(UpgradeInfo.create) 