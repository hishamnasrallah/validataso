import reflex as rx
from surveychat_app.models import Survey
from surveychat_app.state import AppState
from surveychat_app.components.design_system import Button, Input, Alert, Badge, Avatar
import logging
logger = logging.getLogger(__name__)


def sidebar() -> rx.Component:
    """Get retractable sidebar with surveys accordion."""
    logger.info("Rendering sidebar")
    return rx.box(
        # Sidebar content
        rx.vstack(
            # Header with toggle button
            rx.hstack(
                rx.cond(
                    ~AppState.sidebar_collapsed,
                    rx.heading("📊 surveychat", size="4", color=rx.color("blue", 11)),
                    rx.icon("menu", size=20, color=rx.color("blue", 11)),
                ),
                rx.spacer(),
                Button(
                    left_icon=rx.icon(
                        rx.cond(~AppState.sidebar_collapsed, "chevron-left", "chevron-right"),
                        size=16,
                    ),
                    on_click=lambda _: (logger.info("Toggle sidebar clicked"), AppState.toggle_sidebar()),
                    variant="ghost",
                    size="1",
                    color_scheme="gray",
                ),
                width="100%",
                align_items="center",
                margin_bottom="1rem",
            ),
            # Navigation sections
            rx.cond(
                ~AppState.sidebar_collapsed,
                rx.vstack(
                    # Main navigation
                    rx.vstack(
                        rx.heading(
                            "📊 Navigation",
                            size="3",
                            color=rx.color("gray", 11),
                            margin_bottom="0.5rem",
                        ),
                        nav_item("file-text", "Surveys", "surveys"),
                        nav_item("message-square", "Responses", "responses"),
                        nav_item("bar-chart-3", "Analysis", "analysis"),
                        nav_item("settings", "Settings", "settings"),
                        nav_item("user", "Profile", "profile"),
                        width="100%",
                        spacing="1",
                    ),
                    rx.divider(margin="1rem 0"),
                    # Surveys list
                    rx.vstack(
                        rx.heading(
                            "📝 My Surveys",
                            size="3",
                            color=rx.color("gray", 11),
                            margin_bottom="0.5rem",
                        ),
                        rx.cond(
                            len(AppState.saved_surveys) > 0,
                            rx.vstack(
                                rx.foreach(
                                    AppState.saved_surveys,
                                    lambda survey: survey_sidebar_item(survey),
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            rx.text(
                                "No surveys yet",
                                size="2",
                                color=rx.color("gray", 9),
                                text_align="center",
                            ),
                        ),
                        width="100%",
                        spacing="2",
                    ),
                    width="100%",
                    spacing="0",
                ),
                # Collapsed view - essential navigation icons
                rx.vstack(
                    Button(
                        left_icon=rx.icon("file-text", size=18),
                        on_click=lambda _: (logger.info("Navigate to surveys"), AppState.navigate_to("surveys")),
                        variant=rx.cond(AppState.current_page == "surveys", "soft", "ghost"),
                        color_scheme=rx.cond(AppState.current_page == "surveys", "blue", "gray"),
                        size="2",
                        width="100%",
                        padding="0.5rem",
                    ),
                    Button(
                        left_icon=rx.icon("message-square", size=18),
                        on_click=lambda _: (logger.info("Navigate to responses"), AppState.navigate_to("responses")),
                        variant=rx.cond(AppState.current_page == "responses", "soft", "ghost"),
                        color_scheme=rx.cond(AppState.current_page == "responses", "blue", "gray"),
                        size="2",
                        width="100%",
                        padding="0.5rem",
                    ),
                    Button(
                        left_icon=rx.icon("bar-chart-3", size=18),
                        on_click=lambda _: (logger.info("Navigate to analysis"), AppState.navigate_to("analysis")),
                        variant=rx.cond(AppState.current_page == "analysis", "soft", "ghost"),
                        color_scheme=rx.cond(AppState.current_page == "analysis", "blue", "gray"),
                        size="2",
                        width="100%",
                        padding="0.5rem",
                    ),
                    Button(
                        left_icon=rx.icon("settings", size=18),
                        on_click=lambda _: (logger.info("Navigate to settings"), AppState.navigate_to("settings")),
                        variant=rx.cond(AppState.current_page == "settings", "soft", "ghost"),
                        color_scheme=rx.cond(AppState.current_page == "settings", "blue", "gray"),
                        size="2",
                        width="100%",
                        padding="0.5rem",
                    ),
                    Button(
                        left_icon=rx.icon("user", size=18),
                        on_click=lambda _: (logger.info("Navigate to profile"), AppState.navigate_to("profile")),
                        variant=rx.cond(AppState.current_page == "profile", "soft", "ghost"),
                        color_scheme=rx.cond(AppState.current_page == "profile", "blue", "gray"),
                        size="2",
                        width="100%",
                        padding="0.5rem",
                    ),
                    spacing="2",
                    width="100%",
                ),
            ),
            # Footer
            rx.spacer(),
            rx.cond(
                ~AppState.sidebar_collapsed,
                rx.vstack(
                    rx.divider(color=rx.color("gray", 6)),
                    rx.hstack(
                        Avatar(src="", name=AppState.user_email[:2].upper(), size="sm"),
                        rx.text(AppState.user_email, size="2", color=rx.color("gray", 11)),
                        width="100%",
                        align_items="center",
                        spacing="2",
                    ),
                    Button(
                        "Logout",
                        on_click=lambda _: (logger.info("Logout clicked"), AppState.logout()),
                        variant="outline",
                        size="1",
                        width="100%",
                        color_scheme="red",
                    ),
                    width="100%",
                    spacing="2",
                ),
                rx.vstack(
                    Button(
                        left_icon=rx.icon("log-out", size=16),
                        on_click=lambda _: (logger.info("Logout clicked"), AppState.logout()),
                        variant="ghost",
                        size="1",
                        color_scheme="red",
                    ),
                    width="100%",
                ),
            ),
            width="100%",
            height="100%",
            padding="1rem",
            spacing="0",
        ),
        # Sidebar styling
        width=rx.cond(AppState.sidebar_collapsed, "60px", "280px"),
        height="100vh",
        background_color=rx.color("gray", 2),
        border_right=f"1px solid {rx.color('gray', 6)}",
        transition="width 0.3s ease",
        overflow_y="auto",
        position="fixed",
        left="0",
        top="0",
        z_index="999",
    )


def nav_item(icon: str, label: str, page: str) -> rx.Component:
    """Navigation item component"""
    logger.info(f"Rendering nav item: {label} ({page})")
    is_active = AppState.current_page == page

    return Button(
        rx.hstack(
            rx.icon(icon, size=16),
            rx.text(label, size="2", weight="medium"),
            width="100%",
            align_items="center",
            spacing="2",
        ),
        on_click=lambda _: (logger.info(f"Navigation clicked: {page}"), AppState.navigate_to(page)),
        variant=rx.cond(is_active, "soft", "ghost"),
        color_scheme=rx.cond(is_active, "blue", "gray"),
        size="2",
        width="100%",
        justify="start",
    )


def survey_sidebar_item(survey: Survey) -> rx.Component:
    """Individual survey item in the sidebar"""
    is_current = AppState.current_survey_id == survey.id

    return rx.button(
        rx.vstack(
            rx.hstack(
                rx.text(
                    survey.title,
                    size="2",
                    weight="medium",
                    flex="1",
                    min_width="0",
                    overflow="hidden",
                    text_overflow="ellipsis",
                    white_space="nowrap",
                ),
                rx.badge(
                    rx.cond(survey.is_published, "Live", "Draft"),
                    color_scheme=rx.cond(survey.is_published, "green", "orange"),
                    size="1",
                    flex_shrink="0",
                ),
                width="100%",
                align_items="center",
                spacing="2",
            ),
            rx.text(
                f"Created {survey.created_at}",
                size="1",
                color=rx.color("gray", 9),
                white_space="nowrap",
                overflow="hidden",
                text_overflow="ellipsis",
                width="100%",
            ),
            width="100%",
            align_items="start",
            spacing="1",
        ),
        on_click=AppState.edit_survey(survey.id),
        variant=rx.cond(is_current, "soft", "ghost"),
        color_scheme=rx.cond(is_current, "blue", "gray"),
        width="100%",
        justify="start",
        size="1",
        padding="0.5rem",
        min_height="fit-content",
    )


def view_mode_item(icon: str, label: str, mode: str) -> rx.Component:
    """View mode selector item"""
    is_active = AppState.current_view_mode == mode

    return rx.button(
        rx.hstack(
            rx.icon(icon, size=16),
            rx.text(label, size="2", weight="medium"),
            width="100%",
            align_items="center",
            spacing="2",
        ),
        on_click=AppState.set_view_mode(mode),
        variant=rx.cond(is_active, "soft", "ghost"),
        color_scheme=rx.cond(is_active, "blue", "gray"),
        width="100%",
        justify="start",
        size="2",
    )
