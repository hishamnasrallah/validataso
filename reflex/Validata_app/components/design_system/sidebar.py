"""Design system sidebar component matching Storybook implementation."""

import reflex as rx
from Validata_app.state.app_state import AppState
from Validata_app.components.design_system.button import Button
from Validata_app.components.design_system.avatar import Avatar
from Validata_app.components.design_system.icons import (
    ValidataIcon, SidebarMinIcon, SidebarMaxIcon, SidebarMinHoverIcon, SidebarMaxHoverIcon,
    PlusIcon, ChevronBottomIcon, MessageIcon, AlertIcon, HelpIcon, SettingsIcon, 
    UpgradeIcon, ChevronSelectorVerticalIcon
)
from Validata_app.components.design_system.upgradeinfo import UpgradeInfo
from Validata_app.components.design_system.notificationmodal import NotificationModal
import logging

logger = logging.getLogger(__name__)

def project_icon(letter: str, color: str, bg_color: str) -> rx.Component:
    """Create a project icon with letter and colors."""
    return rx.box(
        rx.text(letter, color=color, size="2", weight="medium"),
        width="20px",
        height="20px",
        background=bg_color,
        border_radius="4px",
        display="flex",
        align_items="center",
        justify_content="center",
    )

def report_color_dot(color: str, border_color: str) -> rx.Component:
    """Create a colored dot for reports."""
    return rx.box(
        width="8px",
        height="8px",
        background=color,
        border=f"1px solid {border_color}",
        border_radius="50%",
    )

def nav_item(icon: rx.Component, label: str, on_click=None) -> rx.Component:
    """Create a navigation item."""
    return rx.box(
        rx.hstack(
            icon,
            rx.text(label, size="2", color="#6A6A7E"),
            spacing="2",
            align_items="center",
            width="100%",
        ),
        on_click=on_click,
        padding="8px",
        border_radius="10px",
        cursor="pointer",
        _hover={"background": "#F7F7F8"},
        width="100%",
    )

def Sidebar(class_name: str = "", **kwargs) -> rx.Component:
    """Sidebar component matching Storybook design."""
    
    return rx.box(
        # Notification modal
        rx.cond(
            AppState.show_notifications,
            rx.box(
                NotificationModal(
                    is_open=AppState.show_notifications,
                ),
                position="absolute",
                bottom="0",
                left="calc(100% - 20px)",
                padding_bottom="8px",
                z_index="1000",
            ),
            rx.fragment(),
        ),
        
        # Top Section with Logo
        rx.box(
            rx.hstack(
                # Logo section
                rx.box(
                    rx.box(
                        rx.cond(
                            AppState.sidebar_collapsed,
                            rx.box(
                                ValidataIcon.create(
                                    width=24, 
                                    height=24, 
                                    color="#060510",
                                    class_name="sidebar-logo-mobile-icon"
                                ),
                                on_click=AppState.toggle_sidebar,
                                cursor="pointer",
                                position="relative",
                                width="24px",
                                height="24px",
                                overflow="hidden",
                                class_name="sidebar-logo-mobile",
                                _hover={
                                    ".sidebar-logo-mobile-icon": {"top": "-100%"},
                                    ".sidebar-logo-mobile-hover": {"top": "0"},
                                },
                            ),
                            rx.hstack(
                                ValidataIcon.create(width=24, height=24, color="#060510"),
                                rx.text("Validata", size="2", weight="medium", color="#060510"),
                                spacing="2",
                                align_items="center",
                            ),
                        ),
                        position="relative",
                    ),
                    flex="1",
                ),
                
                # Collapse button
                rx.cond(
                    ~AppState.sidebar_collapsed,
                    rx.box(
                        SidebarMinIcon.create(color="#9999AD", width=16, height=16),
                        on_click=AppState.toggle_sidebar,
                        cursor="pointer",
                        position="relative",
                        width="16px",
                        height="16px",
                        overflow="hidden",
                        class_name="sidebar-button-close",
                        _hover={
                            ".sidebar-button-close-hover": {"left": "0"},
                        },
                    ),
                    rx.fragment(),
                ),
                
                width="100%",
                align_items="center",
                justify="between",
            ),
            height="64px",
            padding="16px",
            border_bottom="1px solid #EDEEEF",
            flex_shrink="0",
        ),
        
        # Main content - only show when not collapsed
        rx.cond(
            ~AppState.sidebar_collapsed,
            rx.box(
                # Create Survey Button + Projects
                rx.box(
                    rx.vstack(
                        rx.box(
                            Button(
                                "Create new survey",
                                left_icon=PlusIcon.create(color="white", width=16, height=16),
                                variant="primary",
                                size="2",
                                width="100%",
                                border_radius="8px",
                                on_click=AppState.create_new_survey,
                            ),
                            height="32px",
                            class_name="sidebar-create",
                        ),
                        
                        # Surveys Section
                        rx.vstack(
                            rx.button(
                                rx.hstack(
                                    ChevronBottomIcon.create(
                                        width=14,
                                        height=14,
                                        color="#9999AD",
                                        class_name=rx.cond(AppState.surveys_expanded, "", "transform rotate-[-90deg]"),
                                        transition="transform 0.2s",
                                    ),
                                    rx.text("Surveys", size="1", color="#9999AD", flex="1", text_align="left"),
                                    spacing="1",
                                    align_items="center",
                                    width="100%",
                                ),
                                on_click=AppState.toggle_surveys_expanded,
                                background="transparent",
                                border="none",
                                padding="4px",
                                cursor="pointer",
                                _hover={"background": "#F7F7F8"},
                                border_radius="4px",
                                width="100%",
                            ),
                            
                            rx.cond(
                                AppState.surveys_expanded,
                                rx.vstack(
                                    # Dynamic surveys from saved_surveys
                                    rx.cond(
                                        AppState.saved_surveys.length() > 0,
                                        rx.foreach(
                                            AppState.saved_surveys,
                                            lambda survey: rx.box(
                                                rx.hstack(
                                                    project_icon(
                                                        rx.cond(
                                                            survey.title,
                                                            survey.title[0].upper(),
                                                            "S"
                                                        ),
                                                        "#1447E6", 
                                                        "rgba(21, 94, 252, 0.1)"
                                                    ),
                                                    rx.text(
                                                        rx.cond(
                                                            survey.title,
                                                            survey.title,
                                                            "Untitled Survey"
                                                        ), 
                                                        size="2", 
                                                        color="#060510", 
                                                        weight="medium", 
                                                        flex="1"
                                                    ),
                                                    spacing="2",
                                                    align_items="center",
                                                    width="100%",
                                                ),
                                                on_click=lambda: AppState.edit_survey(survey.id),
                                                padding="8px",
                                                cursor="pointer",
                                                _hover={"background": "#F7F7F8"},
                                                border_radius="10px",
                                                width="100%",
                                            )
                                        ),
                                        # Fallback when no surveys exist
                                        rx.box(
                                            rx.text("No surveys yet", size="2", color="#9999AD", style={"font-style": "italic"}),
                                            padding="8px",
                                            width="100%",
                                        )
                                    ),
                                    spacing="1",
                                    width="100%",
                                ),
                                rx.fragment(),
                            ),
                            spacing="1",
                            width="100%",
                        ),
                        
                        # Reports Section
                        rx.box(
                            rx.vstack(
                                rx.button(
                                    rx.hstack(
                                        ChevronBottomIcon.create(
                                            width=14,
                                            height=14,
                                            color="#9999AD",
                                            class_name=rx.cond(AppState.reports_expanded, "", "transform rotate-[-90deg]"),
                                            transition="transform 0.2s",
                                        ),
                                        rx.text("Recent Analysis", size="1", color="#9999AD", flex="1", text_align="left"),
                                        spacing="1",
                                        align_items="center",
                                        width="100%",
                                    ),
                                    on_click=AppState.toggle_reports_expanded,
                                    background="transparent",
                                    border="none",
                                    padding="4px",
                                    cursor="pointer",
                                    _hover={"background": "#F7F7F8"},
                                    border_radius="4px",
                                    width="100%",
                                ),
                                
                                rx.cond(
                                    AppState.reports_expanded,
                                    rx.vstack(
                                        rx.box(
                                            rx.hstack(
                                                report_color_dot("#2B7FFF", "#DAE7FF"),
                                                rx.text("Custom report", size="2", color="#6A6A7E", flex="1"),
                                                spacing="2",
                                                align_items="center",
                                                width="100%",
                                            ),
                                            on_click=lambda: AppState.navigate_to("analysis"),
                                            padding="8px",
                                            cursor="pointer",
                                            _hover={"background": "#F7F7F8"},
                                            border_radius="10px",
                                            width="100%",
                                        ),
                                        rx.box(
                                            rx.hstack(
                                                report_color_dot("#FF6900", "#FFEDD5"),
                                                rx.text("Custom report", size="2", color="#6A6A7E", flex="1"),
                                                spacing="2",
                                                align_items="center",
                                                width="100%",
                                            ),
                                            on_click=lambda: AppState.navigate_to("analysis"),
                                            padding="8px",
                                            cursor="pointer",
                                            _hover={"background": "#F7F7F8"},
                                            border_radius="10px",
                                            width="100%",
                                        ),
                                        rx.box(
                                            rx.hstack(
                                                report_color_dot("#B9BDCE", "#EDEEEF"),
                                                rx.text("Custom report", size="2", color="#6A6A7E", flex="1"),
                                                spacing="2",
                                                align_items="center",
                                                width="100%",
                                            ),
                                            on_click=lambda: AppState.navigate_to("analysis"),
                                            padding="8px",
                                            cursor="pointer",
                                            _hover={"background": "#F7F7F8"},
                                            border_radius="10px",
                                            width="100%",
                                        ),
                                        spacing="1",
                                        width="100%",
                                    ),
                                    rx.fragment(),
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            padding="0 16px",
                            flex="1",
                        ),
                        
                        # Bottom Section
                        rx.box(
                            rx.vstack(
                                # Bottom Menu Items
                                rx.vstack(
                                    # Notifications
                                    rx.box(
                                        rx.hstack(
                                            AlertIcon.create(width=16, height=16, color="#9999AD"),
                                            rx.text("Notifications", size="2", color="#6A6A7E", flex="1"),
                                            rx.box(
                                                rx.text("3", size="1", color="#6A6A7E"),
                                                padding="2px 6px",
                                                background="white",
                                                border="1px solid #DFE1E6",
                                                border_radius="4px",
                                                box_shadow="0px 1px 2px rgba(0,0,0,0.05)",
                                            ),
                                            spacing="2",
                                            align_items="center",
                                            width="100%",
                                        ),
                                        on_click=AppState.toggle_notifications,
                                        padding="8px",
                                        cursor="pointer",
                                        _hover={"background": "#F7F7F8"},
                                        border_radius="10px",
                                        width="100%",
                                    ),
                                    
                                    # Support
                                    rx.box(
                                        rx.hstack(
                                            HelpIcon.create(width=16, height=16, color="#9999AD"),
                                            rx.text("Support", size="2", color="#6A6A7E", flex="1"),
                                            spacing="2",
                                            align_items="center",
                                            width="100%",
                                        ),
                                        on_click=lambda: AppState.navigate_to("help"),
                                        padding="8px",
                                        cursor="pointer",
                                        _hover={"background": "#F7F7F8"},
                                        border_radius="10px",
                                        width="100%",
                                    ),
                                    
                                    # Settings
                                    rx.box(
                                        rx.hstack(
                                            SettingsIcon.create(width=16, height=16, color="#9999AD"),
                                            rx.text("Settings", size="2", color="#6A6A7E", flex="1"),
                                            spacing="2",
                                            align_items="center",
                                            width="100%",
                                        ),
                                        on_click=lambda: AppState.navigate_to("settings"),
                                        padding="8px",
                                        cursor="pointer",
                                        _hover={"background": "#F7F7F8"},
                                        border_radius="10px",
                                        width="100%",
                                    ),
                                    spacing="1",
                                    width="100%",
                                ),
                                
                                # Upgrade Info
                                UpgradeInfo(),
                                
                                # User Profile
                                rx.box(
                                    rx.hstack(
                                        Avatar(size="32", name="M", color="green", variant="square"),
                                        rx.vstack(
                                            rx.text("Maher Jilani", size="2", weight="medium", color="#060510", white_space="nowrap", overflow="hidden", text_overflow="ellipsis"),
                                            rx.text("maher@validata.so", size="1", color="#6A6A7E", white_space="nowrap", overflow="hidden", text_overflow="ellipsis"),
                                            spacing="0",
                                            align_items="start",
                                            flex="1",
                                            min_width="0",
                                        ),
                                        ChevronSelectorVerticalIcon.create(width=16, height=16, color="#9999AD"),
                                        spacing="2",
                                        align_items="center",
                                        width="100%",
                                    ),
                                    on_click=lambda: AppState.navigate_to("profile"),
                                    padding="8px",
                                    cursor="pointer",
                                    _hover={"background": "#F7F7F8"},
                                    border_radius="12px",
                                    width="100%",
                                ),
                                spacing="3",
                                width="100%",
                            ),
                            padding="16px",
                            flex_shrink="0",
                        ),
                        
                        display="flex",
                        flex_direction="column",
                        height="calc(100vh - 64px)",
                        overflow_y="auto",
                    ),
                    padding="16px",
                ),
                
                display="flex",
                flex_direction="column",
                height="calc(100vh - 64px)",
                overflow_y="auto",
            ),
            rx.fragment(),
        ),
        
        # Sidebar styling
        height="100vh",
        background="white",
        border_right="1px solid #EDEEEF",
        display="flex",
        flex_direction="column",
        width=rx.cond(AppState.sidebar_collapsed, "64px", "276px"),
        position="fixed",
        left="0",
        top="0",
        z_index="100",
        transition="width 0.3s ease",
        class_name=f"sidebar {rx.cond(AppState.sidebar_collapsed, 'sidebar-collapsed', '')} {class_name}",
        **kwargs
    ) 