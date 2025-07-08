import reflex as rx
import logging
from functools import wraps
from typing import Any, Dict, Optional, List
from ...state import AppState
from ...models import Survey, User
from .button import Button
from .avatar import Avatar
from .badge import Badge
from .upgradeinfo import UpgradeInfo
from .notificationmodal import NotificationModal
from .icons import (
    ValidataIcon, ChevronLeftIcon, ChevronRightIcon, PlusIcon, 
    ChevronBottomIcon, AlertIcon, HelpIcon, SettingsIcon, 
    ChevronTopIcon, LogoutIcon, File2Icon
)

logger = logging.getLogger(__name__)

def log_component_creation(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info(f"Creating component: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

def project_icon(letter: str, color: str, bg_color: str) -> rx.Component:
    """Project icon component matching storybook design"""
    return rx.box(
        rx.text(
            letter,
            font_size="12px",
            font_weight="600",
            color=color,
        ),
        width="20px",
        height="20px",
        border_radius="6px",
        background_color=bg_color,
        display="flex",
        align_items="center",
        justify_content="center",
    )

def report_color_dot(color: str, border_color: str) -> rx.Component:
    """Report color dot component matching storybook design"""
    return rx.box(
        rx.box(
            width="4px",
            height="4px",
            border_radius="50%",
            background_color=color,
        ),
        width="16px",
        height="16px",
        border_radius="2px",
        border=f"1px solid {border_color}",
        display="flex",
        align_items="center",
        justify_content="center",
    )

@log_component_creation
def Sidebar(**kwargs) -> rx.Component:
    """Main sidebar component matching storybook design"""
    return rx.box(
        # Sidebar container
        rx.box(
            # Top section with logo
            rx.box(
                rx.box(
                    # Logo section
                    rx.hstack(
                        rx.box(
                            ValidataIcon.create(color="#060510", width=24, height=24),
                            cursor="pointer",
                            on_click=AppState.toggle_sidebar,
                        ),
                        rx.cond(
                            ~AppState.sidebar_collapsed,
                            rx.text(
                                "Validata",
                                font_size="14px",
                                font_weight="600",
                                color="#060510",
                            ),
                        ),
                        align_items="center",
                        spacing="2",
                    ),
                    # Collapse button
                    rx.cond(
                        ~AppState.sidebar_collapsed,
                        rx.box(
                            ChevronLeftIcon.create(color="#9999AD", width=16, height=16),
                            cursor="pointer",
                            on_click=AppState.toggle_sidebar,
                            _hover={"color": "#060510"},
                        ),
                    ),
                    display="flex",
                    justify_content="space-between",
                    align_items="center",
                    width="100%",
                ),
                height="64px",
                padding="16px",
                border_bottom="1px solid #EDEEEF",
            ),
            
            # Main content area
            rx.box(
                # Create survey section
                rx.cond(
                    ~AppState.sidebar_collapsed,
                    rx.box(
                        Button(
                            "Create new survey",
                            left_icon=PlusIcon.create(color="white", width=16, height=16),
                            variant="solid",
                            size="2",
                            width="100%",
                            border_radius="8px",
                            on_click=AppState.create_new_survey,
                        ),
                        padding="16px",
                    ),
                ),
                
                # Surveys section
                rx.cond(
                    ~AppState.sidebar_collapsed,
                    rx.box(
                        # Surveys header
                        rx.hstack(
                            rx.cond(
                                AppState.surveys_expanded,
                                ChevronBottomIcon.create(color="#9999AD", width=14, height=14),
                                ChevronRightIcon.create(color="#9999AD", width=14, height=14),
                            ),
                            rx.text(
                                "Surveys",
                                font_size="12px",
                                color="#9999AD",
                            ),
                            cursor="pointer",
                            on_click=AppState.toggle_surveys_expanded,
                            align_items="center",
                            spacing="1",
                            padding="4px 8px",
                            width="100%",
                            _hover={"background_color": "#F5F5F5"},
                            border_radius="4px",
                        ),
                        
                        # Surveys list
                        rx.cond(
                            AppState.surveys_expanded,
                            rx.vstack(
                                # Demo Project
                                rx.hstack(
                                    project_icon("D", "#1447E6", "rgba(21, 94, 252, 0.1)"),
                                    rx.text(
                                        "Demo Project",
                                        font_size="14px",
                                        font_weight="500",
                                        color="#060510",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                    on_click=AppState.navigate_to("surveys"),
                                ),
                                
                                # Remote survey
                                rx.hstack(
                                    project_icon("R", "#008235", "#F0FDF4"),
                                    rx.text(
                                        "Remote survey",
                                        font_size="14px",
                                        font_weight="500",
                                        color="#060510",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                ),
                                
                                # On-site survey
                                rx.hstack(
                                    project_icon("O", "#CB3500", "#FFF6ED"),
                                    rx.text(
                                        "On-site survey",
                                        font_size="14px",
                                        font_weight="500",
                                        color="#060510",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                ),
                                spacing="1",
                                width="100%",
                            ),
                        ),
                        padding="0 16px 16px 16px",
                        spacing="1",
                    ),
                    
                                         # Collapsed view - just essential icons
                     rx.vstack(
                         Button(
                             "",
                             left_icon=File2Icon.create(color="#9999AD", width=18, height=18),
                             on_click=AppState.navigate_to("surveys"),
                             variant=rx.cond(AppState.current_page == "surveys", "soft", "ghost"),
                             size="2",
                             width="100%",
                             padding="8px",
                         ),
                         Button(
                             "",
                             left_icon=PlusIcon.create(color="#9999AD", width=18, height=18),
                             on_click=AppState.create_new_survey,
                             variant="ghost",
                             size="2",
                             width="100%",
                             padding="8px",
                         ),
                        spacing="2",
                        width="100%",
                        padding="16px 8px",
                    ),
                ),
                
                # Recent Analysis section
                rx.cond(
                    ~AppState.sidebar_collapsed,
                    rx.box(
                        # Reports header
                        rx.hstack(
                            rx.cond(
                                AppState.reports_expanded,
                                ChevronBottomIcon.create(color="#9999AD", width=14, height=14),
                                ChevronRightIcon.create(color="#9999AD", width=14, height=14),
                            ),
                            rx.text(
                                "Recent Analysis",
                                font_size="12px",
                                color="#9999AD",
                            ),
                            cursor="pointer",
                            on_click=AppState.toggle_reports_expanded,
                            align_items="center",
                            spacing="1",
                            padding="4px 8px",
                            width="100%",
                            _hover={"background_color": "#F5F5F5"},
                            border_radius="4px",
                        ),
                        
                        # Reports list
                        rx.cond(
                            AppState.reports_expanded,
                            rx.vstack(
                                # Custom report 1
                                rx.hstack(
                                    report_color_dot("#2B7FFF", "#DAE7FF"),
                                    rx.text(
                                        "Custom report",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                    on_click=AppState.navigate_to("analysis"),
                                ),
                                
                                # Custom report 2
                                rx.hstack(
                                    report_color_dot("#FF6900", "#FFEDD5"),
                                    rx.text(
                                        "Custom report",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                ),
                                
                                # Custom report 3
                                rx.hstack(
                                    report_color_dot("#B9BDCE", "#EDEEEF"),
                                    rx.text(
                                        "Custom report",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                ),
                                spacing="1",
                                width="100%",
                            ),
                        ),
                        padding="0 16px 16px 16px",
                        spacing="1",
                    ),
                ),
                
                # Spacer
                rx.spacer(),
                
                # Bottom section
                rx.box(
                    rx.cond(
                        ~AppState.sidebar_collapsed,
                        rx.vstack(
                            # Bottom menu items
                            rx.vstack(
                                # Notifications
                                rx.hstack(
                                    AlertIcon.create(color="#9999AD", width=16, height=16),
                                    rx.text(
                                        "Notifications",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    rx.spacer(),
                                    Badge(
                                        "3",
                                        variant="surface",
                                        color_scheme="gray",
                                        size="1",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                    on_click=AppState.toggle_notifications,
                                ),
                                
                                # Support
                                rx.hstack(
                                    HelpIcon.create(color="#9999AD", width=16, height=16),
                                    rx.text(
                                        "Support",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                    on_click=AppState.navigate_to("support"),
                                ),
                                
                                # Settings
                                rx.hstack(
                                    SettingsIcon.create(color="#9999AD", width=16, height=16),
                                    rx.text(
                                        "Settings",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    padding="8px 4px",
                                    align_items="center",
                                    spacing="2",
                                    width="100%",
                                    _hover={"background_color": "#F5F5F5"},
                                    border_radius="10px",
                                    cursor="pointer",
                                    on_click=AppState.navigate_to("settings"),
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            
                            # Upgrade info
                            UpgradeInfo(),
                            
                            # User profile section
                            rx.hstack(
                                Avatar(
                                    name=rx.cond(AppState.user_email, AppState.user_email[:2].upper(), "M"),
                                    size="2",
                                    color_scheme="green",
                                ),
                                rx.vstack(
                                    rx.text(
                                        rx.cond(AppState.user_email, AppState.user_email.split("@")[0], "User"),
                                        font_size="14px",
                                        font_weight="600",
                                        color="#060510",
                                        overflow="hidden",
                                        text_overflow="ellipsis",
                                        white_space="nowrap",
                                    ),
                                    rx.text(
                                        rx.cond(AppState.user_email, AppState.user_email, "user@validata.so"),
                                        font_size="12px",
                                        color="#6A6A7E",
                                        overflow="hidden",
                                        text_overflow="ellipsis",
                                        white_space="nowrap",
                                    ),
                                    align_items="start",
                                    spacing="1",
                                    flex="1",
                                    min_width="0",
                                ),
                                ChevronTopIcon.create(color="#9999AD", width=16, height=16),
                                padding="8px",
                                align_items="center",
                                spacing="2",
                                width="100%",
                                _hover={"background_color": "#F5F5F5"},
                                border_radius="12px",
                                cursor="pointer",
                                on_click=AppState.logout,
                            ),
                            spacing="3",
                            width="100%",
                        ),
                        
                        # Collapsed bottom section
                        rx.vstack(
                            Button(
                                "",
                                left_icon=AlertIcon.create(color="#9999AD", width=16, height=16),
                                variant="ghost",
                                size="2",
                                width="100%",
                                padding="8px",
                                on_click=AppState.toggle_notifications,
                            ),
                            Button(
                                "",
                                left_icon=SettingsIcon.create(color="#9999AD", width=16, height=16),
                                variant="ghost",
                                size="2",
                                width="100%",
                                padding="8px",
                                on_click=AppState.navigate_to("settings"),
                            ),
                            Button(
                                "",
                                left_icon=LogoutIcon.create(color="#FF4444", width=16, height=16),
                                variant="ghost",
                                size="2",
                                width="100%",
                                padding="8px",
                                color_scheme="red",
                                on_click=AppState.logout,
                            ),
                            spacing="2",
                            width="100%",
                        ),
                    ),
                    padding="16px",
                ),
                display="flex",
                flex_direction="column",
                height="calc(100vh - 64px)",
            ),
            background_color="white",
            border_right="1px solid #EDEEEF",
            height="100vh",
            width=rx.cond(AppState.sidebar_collapsed, "64px", "276px"),
            transition="width 0.3s ease",
            overflow_y="auto",
            position="fixed",
            left="0",
            top="0",
            z_index="999",
        ),
        
        # Notification modal
        rx.cond(
            AppState.show_notifications,
            rx.box(
                NotificationModal(
                    is_open=AppState.show_notifications,
                    on_close=AppState.toggle_notifications,
                ),
                position="absolute",
                bottom="16px",
                left="calc(100% - 20px)",
                z_index="1000",
            ),
        ),
        **kwargs
    ) 