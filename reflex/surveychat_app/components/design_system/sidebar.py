import reflex as rx
import logging
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from functools import wraps
from .button import Button
from .avatar import Avatar
from .modal import Modal
from .upgrade_info import UpgradeInfo

logger = logging.getLogger(__name__)

def log_component_creation(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Creating Sidebar component with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        logger.info(f"Sidebar component created successfully")
        return result
    return wrapper

class SidebarState(rx.State):
    surveys_expanded: bool = True
    reports_expanded: bool = True
    open_notification: bool = False
    open_sidebar: bool = False
    user_name: str = "Maher Jilani"
    user_email: str = "maher@validata.so"
    notification_count: int = 3
    projects: List[dict] = [
        {"letter": "D", "color": "#1447E6", "bg_color": "rgba(21, 94, 252, 0.1)", "name": "Demo Project"},
        {"letter": "R", "color": "#008235", "bg_color": "#F0FDF4", "name": "Remote survey"},
        {"letter": "O", "color": "#CB3500", "bg_color": "#FFF6ED", "name": "On-site survey"}
    ]
    reports: List[dict] = [
        {"color": "#2B7FFF", "bg_color": "#DAE7FF", "name": "Custom report"},
        {"color": "#FF6900", "bg_color": "#FFEDD5", "name": "Custom report"},
        {"color": "#B9BDCE", "bg_color": "#EDEEEF", "name": "Custom report"}
    ]

    @rx.event
    def toggle_surveys(self):
        logger.info("Toggling surveys_expanded")
        self.surveys_expanded = not self.surveys_expanded

    @rx.event
    def toggle_reports(self):
        logger.info("Toggling reports_expanded")
        self.reports_expanded = not self.reports_expanded

    @rx.event
    def toggle_notification(self):
        logger.info("Toggling open_notification")
        self.open_notification = not self.open_notification

    @rx.event
    def toggle_sidebar(self):
        logger.info("Toggling open_sidebar")
        self.open_sidebar = not self.open_sidebar

    @rx.event
    def create_survey(self):
        logger.info("Create survey clicked")
        pass

class ProjectIcon(rx.Component):
    def render(self):
        return rx.box(
            rx.text(self.props["letter"], color=self.props["color"], font_weight="bold"),
            bg=self.props["bg_color"],
            border_radius="50%",
            width="32px",
            height="32px",
            display="flex",
            align_items="center",
            justify_content="center",
        )

class ReportColorDot(rx.Component):
    def render(self):
        return rx.box(
            width="12px",
            height="12px",
            border_radius="50%",
            bg=self.props["color"],
            border=f"2px solid {self.props['border_color']}",
        )

class Sidebar(rx.Component):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
    def render(self) -> rx.Component:
        state = SidebarState
        logger.info("Rendering Sidebar component")
        return rx.box(
            rx.cond(
                state.open_notification,
                rx.box(
                    Modal(
                        is_open=state.open_notification,
                        on_close=lambda _: state.toggle_notification(),
                        title="Notifications",
                        content=f"You have {state.notification_count} new notifications"
                    ),
                    position="absolute",
                ),
                rx.box(),
            ),
            rx.box(
                rx.box(
                    rx.text("Logo", font_weight="bold"),
                    height="24px",
                    class_name="sidebar-logo-mobile",
                    on_click=lambda _: state.toggle_sidebar()
                ),
                position="relative"
            ),
            rx.box(
                rx.box(
                    rx.text("×", font_size="24px"),
                    overflow="hidden",
                    class_name="sidebar-button-close",
                    on_click=lambda _: state.toggle_sidebar()
                ),
                height="64px",
            ),
            rx.box(
                rx.button(
                    "Create Survey",
                    width="100%",
                    border_radius="8px",
                    on_click=lambda _: state.create_survey()
                ),
                position="relative",
            ),
            rx.box(
                rx.box(
                    rx.text("Surveys"),
                    rx.box(
                        rx.text("▶"),
                        width="14px",
                        height="14px",
                        transform=rx.cond(state.surveys_expanded, "", "rotate(-90deg)"),
                        transition="transform 0.3s"
                    ),
                    bg="transparent",
                    border="none",
                    on_click=lambda _: state.toggle_surveys()
                ),
                rx.cond(
                    state.surveys_expanded,
                    rx.vstack(
                        rx.foreach(
                            state.projects,
                            lambda project: rx.box(
                                ProjectIcon(
                                    letter=project["letter"],
                                    color=project["color"],
                                    bg_color=project["bg_color"]
                                ),
                                rx.text(project["name"])
                            )
                        )
                    ),
                    rx.box()
                ),
            ),
            rx.box(
                rx.box(
                    rx.text("Reports"),
                    rx.box(
                        rx.text("▶"),
                        width="14px",
                        height="14px",
                        transform=rx.cond(state.reports_expanded, "", "rotate(-90deg)"),
                        transition="transform 0.3s"
                    ),
                    bg="transparent",
                    border="none",
                    on_click=lambda _: state.toggle_reports()
                ),
                rx.cond(
                    state.reports_expanded,
                    rx.vstack(
                        rx.foreach(
                            state.reports,
                            lambda report: rx.box(
                                ReportColorDot(
                                    color=report["color"],
                                    border_color=report["bg_color"]
                                ),
                                rx.text(report["name"])
                            )
                        )
                    ),
                    rx.box()
                ),
            ),
            rx.box(
                rx.box(
                    rx.text("🔔"),
                    rx.box(
                        str(state.notification_count),
                        px="6px",
                        py="2px",
                        bg="#F87171",
                        color="#fff",
                        font_size="12px",
                        font_weight="bold",
                        border_radius="10px",
                        _hover={"bg": "#F9FAFB"},
                        on_click=lambda _: state.toggle_notification()
                    ),
                    rx.box(),
                ),
            ),
            rx.box(
                rx.text(state.user_name, font_size="14px", font_weight="600"),
                rx.text(state.user_email, font_size="12px", color="#6A6A7E"),
            ),
            flex_direction="column",
            position="relative",
            width=rx.cond(state.open_sidebar, "64px", "276px"),
            class_name=rx.cond(state.open_sidebar, "sidebar sidebar-open", "sidebar"),
            transition="0.3s",
            as_="aside"
        )

Sidebar.create = log_component_creation(Sidebar.create) 