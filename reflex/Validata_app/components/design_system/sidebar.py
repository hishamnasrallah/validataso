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

def get_survey_icon_color(status: str) -> tuple[str, str]:
    """Get icon color based on survey status"""
    if status == "published":
        return "#008235", "#F0FDF4"  # Green for published
    elif status == "draft":
        return "#CB3500", "#FFF6ED"  # Orange for draft
    else:
        return "#1447E6", "rgba(21, 94, 252, 0.1)"  # Blue for other statuses

def survey_item(survey: Survey, index: int) -> rx.Component:
    """Create a survey item component"""
    # Get first letter of survey title for icon - use rx.cond for Reflex Vars
    first_letter = rx.cond(survey.title, survey.title[0].upper(), "S")
    # Use rx.cond for status-based color selection
    color = rx.cond(
        survey.status == "published", "#008235",
        rx.cond(survey.status == "draft", "#CB3500", "#1447E6")
    )
    bg_color = rx.cond(
        survey.status == "published", "#F0FDF4",
        rx.cond(survey.status == "draft", "#FFF6ED", "rgba(21, 94, 252, 0.1)")
    )
    
    return rx.hstack(
        rx.box(
            rx.text(
                first_letter,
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
        ),
        rx.box(
            rx.text(
                survey.title,
                font_size="14px",
                font_weight="500",
                color="#060510",
                white_space="nowrap",
                overflow="hidden",
                text_overflow="ellipsis",
            ),
            rx.cond(
                survey.status == "published",
                rx.text(
                    "Published",
                    font_size="11px",
                    color="#008235",
                    font_weight="400",
                ),
                rx.cond(
                    survey.status == "draft",
                    rx.text(
                        "Draft",
                        font_size="11px",
                        color="#CB3500",
                        font_weight="400",
                    ),
                    rx.text(
                        survey.status.capitalize(),
                        font_size="11px",
                        color="#9999AD",
                        font_weight="400",
                    ),
                ),
            ),
            flex="1",
            min_width="0",
        ),
        padding="8px 4px",
        align_items="center",
        spacing="2",
        width="100%",
        _hover={"background_color": "#F5F5F5"},
        border_radius="10px",
        cursor="pointer",
        on_click=lambda: AppState.edit_survey(survey.id),
    )

def empty_surveys_message() -> rx.Component:
    """Show empty state when no surveys exist"""
    return rx.box(
        rx.vstack(
            rx.text(
                "No surveys yet",
                font_size="14px",
                color="#6A6A7E",
                font_weight="500",
            ),
            rx.text(
                "Create your first survey to get started",
                font_size="12px",
                color="#9999AD",
                text_align="center",
            ),
            spacing="1",
            align_items="center",
        ),
        padding="16px 8px",
        text_align="center",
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
                            rx.cond(
                                AppState.saved_surveys.length() > 0,
                                rx.text(
                                    f"({AppState.saved_surveys.length()})",
                                    font_size="12px",
                                    color="#9999AD",
                                ),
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
                        
                        # Surveys list - now using dynamic data
                        rx.cond(
                            AppState.surveys_expanded,
                            rx.cond(
                                AppState.saved_surveys.length() > 0,
                                rx.vstack(
                                    rx.foreach(
                                        AppState.saved_surveys,
                                        lambda survey, index: survey_item(survey, index),
                                    ),
                                    spacing="1",
                                    width="100%",
                                ),
                                empty_surveys_message(),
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
                
                # Recent Analysis section - also use dynamic data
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
                        
                        # Reports list - show recent survey responses
                        rx.cond(
                            AppState.reports_expanded,
                            rx.cond(
                                AppState.response_data.length() > 0,
                                rx.vstack(
                                    rx.foreach(
                                        AppState.response_data[:3],  # Show only first 3 recent responses
                                        lambda response, index: rx.hstack(
                                            report_color_dot("#2B7FFF", "#DAE7FF"),
                                            rx.text(
                                                f"Analysis {index + 1}",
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
                                    ),
                                    spacing="1",
                                    width="100%",
                                ),
                                rx.box(
                                    rx.text(
                                        "No analysis yet",
                                        font_size="14px",
                                        color="#6A6A7E",
                                    ),
                                    padding="16px 8px",
                                    text_align="center",
                                ),
                            ),
                        ),
                        padding="0 16px 16px 16px",
                        spacing="1",
                    ),
                ),
                
                # Bottom section with user profile
                rx.box(
                    rx.cond(
                        ~AppState.sidebar_collapsed,
                        rx.vstack(
                            # Settings
                            rx.hstack(
                                SettingsIcon.create(color="#9999AD", width=16, height=16),
                                rx.text(
                                    "Settings",
                                    font_size="14px",
                                    color="#6A6A7E",
                                ),
                                padding="12px 16px",
                                align_items="center",
                                spacing="2",
                                width="100%",
                                _hover={"background_color": "#F5F5F5"},
                                border_radius="10px",
                                cursor="pointer",
                                on_click=AppState.navigate_to("settings"),
                            ),
                            
                            # Help
                            rx.hstack(
                                HelpIcon.create(color="#9999AD", width=16, height=16),
                                rx.text(
                                    "Help",
                                    font_size="14px",
                                    color="#6A6A7E",
                                ),
                                padding="12px 16px",
                                align_items="center",
                                spacing="2",
                                width="100%",
                                _hover={"background_color": "#F5F5F5"},
                                border_radius="10px",
                                cursor="pointer",
                            ),
                            
                            # User profile - fix navigation to profile instead of logout
                            rx.hstack(
                                Avatar(
                                    size="sm",
                                    src="",
                                    fallback="U",
                                ),
                                rx.box(
                                    rx.text(
                                        rx.cond(
                                            AppState.user_display_name != "",
                                            AppState.user_display_name,
                                            AppState.user_email,
                                        ),
                                        font_size="14px",
                                        color="#060510",
                                        font_weight="500",
                                    ),
                                    rx.text(
                                        "View Profile",
                                        font_size="12px",
                                        color="#9999AD",
                                    ),
                                    flex="1",
                                ),
                                padding="12px 16px",
                                align_items="center",
                                spacing="2",
                                width="100%",
                                _hover={"background_color": "#F5F5F5"},
                                border_radius="10px",
                                cursor="pointer",
                                on_click=AppState.navigate_to("profile"),  # Fixed: navigate to profile, not logout
                            ),
                            
                            # Logout button
                            rx.hstack(
                                LogoutIcon.create(color="#FF4444", width=16, height=16),
                                rx.text(
                                    "Logout",
                                    font_size="14px",
                                    color="#FF4444",
                                ),
                                padding="12px 16px",
                                align_items="center",
                                spacing="2",
                                width="100%",
                                _hover={"background_color": "#FFF6F6"},
                                border_radius="10px",
                                cursor="pointer",
                                on_click=AppState.logout,
                            ),
                            
                            spacing="1",
                            width="100%",
                        ),
                        
                        # Collapsed view - user avatar only
                        rx.vstack(
                            Button(
                                "",
                                left_icon=Avatar(size="sm", src="", fallback="U"),
                                on_click=AppState.navigate_to("profile"),
                                variant="ghost",
                                size="2",
                                width="100%",
                                padding="8px",
                            ),
                            spacing="2",
                            width="100%",
                        ),
                    ),
                    padding="16px",
                    border_top="1px solid #EDEEEF",
                    position="absolute",
                    bottom="0",
                    left="0",
                    right="0",
                ),
                
                # Notification bell
                rx.cond(
                    AppState.show_notifications,
                    NotificationModal(),
                ),
                
                # Upgrade info if needed
                rx.cond(
                    ~AppState.sidebar_collapsed,
                    UpgradeInfo(),
                ),
                
                position="relative",
                height="calc(100vh - 64px)",
                overflow_y="auto",
                padding_bottom="200px",  # Space for bottom section
            ),
        ),
        
        # Sidebar styling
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
    ) 