from .pages import *
from .components import *
from .pages.design_system_demo import page as design_system_demo_page
import reflex as rx

__all__ = [
    *pages.__all__,
    *components.__all__,
    "design_system_demo_page"
]

def get_head():
    return [
        rx.html("link", rel="stylesheet", href="/components/design_system.css")
    ]

rx.config.get_head = get_head
