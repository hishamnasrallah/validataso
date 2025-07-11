"""Analytics page for the Validata application."""

import reflex as rx
from typing import Dict, Any

from Validata_app.state.analytics_state import AnalyticsState
from Validata_app.components.design_system import Button, Badge, Loading, Alert


def analytics_header() -> rx.Component:
    """Header for the analytics page."""
    return rx.vstack(
        rx.heading("📊 Survey Analytics", size="6", margin_bottom="1rem"),
        rx.text(
            "Comprehensive insights into your survey performance and respondent behavior",
            color="gray.600",
            font_size="lg",
        ),
        spacing="4",
        align="start",
        width="100%",
    )


def metrics_card(title: str, value: str, icon: str, color: str) -> rx.Component:
    """Create a metrics card component."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon(icon, size=24, color=f"{color}.500"),
                rx.text(title, font_weight="600", color="gray.600"),
                width="100%",
                justify="between",
            ),
            rx.text(
                value,
                font_size="3xl",
                font_weight="700",
                color=f"{color}.600",
            ),
            spacing="3",
            align="start",
            width="100%",
        ),
        bg="white",
        border_radius="lg",
        border="1px solid",
        border_color="gray.200",
        padding="6",
        height="120px",
    )


def analytics_overview(state: AnalyticsState) -> rx.Component:
    """Overview metrics section."""
    if not state.survey_analytics:
        return rx.text("No analytics data available", color="gray.500")

    analytics = state.survey_analytics

    return rx.grid(
        metrics_card("Total Responses", str(analytics.get("total_responses", 0)), "users", "blue"),
        metrics_card(
            "Completion Rate", f"{analytics.get('completion_rate', 0)}%", "check-circle", "green"
        ),
        metrics_card(
            "Recent Responses", str(analytics.get("recent_responses", 0)), "trending-up", "purple"
        ),
        metrics_card(
            "Avg/Day", str(analytics.get("avg_responses_per_day", 0)), "calendar", "orange"
        ),
        columns="4",
        spacing="4",
        width="100%",
    )


def response_trends_chart(state: AnalyticsState) -> rx.Component:
    """Response trends chart component."""
    return rx.box(
        rx.vstack(
            rx.heading("Response Trends", size="5"),
            rx.cond(
                state.response_trends,
                rx.vstack(
                    rx.text("Response trends data available", color="gray.600"),
                    rx.text("Chart visualization coming soon", color="blue.600"),
                    spacing="4",
                    width="100%",
                ),
                rx.text("No response trends data available", color="gray.500"),
            ),
            spacing="4",
            align="start",
            width="100%",
        ),
        bg="white",
        border_radius="lg",
        border="1px solid",
        border_color="gray.200",
        padding="6",
        width="100%",
    )


def question_analytics_section(state: AnalyticsState) -> rx.Component:
    """Question analytics section."""
    return rx.box(
        rx.vstack(
            rx.heading("Question Analytics", size="5"),
            rx.cond(
                state.question_analytics.get("questions", {}),
                rx.vstack(
                    rx.text("Question analytics available", color="gray.600"),
                    rx.text("Detailed question analysis coming soon", color="blue.600"),
                    spacing="4",
                    width="100%",
                ),
                rx.text("No question analytics data available", color="gray.500"),
            ),
            spacing="4",
            align="start",
            width="100%",
        ),
        bg="white",
        border_radius="lg",
        border="1px solid",
        border_color="gray.200",
        padding="6",
        width="100%",
    )


def export_controls(state: AnalyticsState) -> rx.Component:
    """Export and filter controls."""
    return rx.hstack(
        Button(
            "Export Overview",
            left_icon=rx.icon("file-text", size=16),
            on_click=lambda: state.export_analytics(
                state.selected_survey_for_analytics, "overview", state.selected_export_format
            ),
            variant="outline",
            size="3",
            is_disabled=not state.selected_survey_for_analytics,
        ),
        Button(
            "Export Trends",
            left_icon=rx.icon("trending-up", size=16),
            on_click=lambda: state.export_analytics(
                state.selected_survey_for_analytics, "trends", state.selected_export_format
            ),
            variant="outline",
            size="3",
            is_disabled=not state.selected_survey_for_analytics,
        ),
        Button(
            "Export Questions",
            left_icon=rx.icon("help-circle", size=16),
            on_click=lambda: state.export_analytics(
                state.selected_survey_for_analytics, "questions", state.selected_export_format
            ),
            variant="outline",
            size="3",
            is_disabled=not state.selected_survey_for_analytics,
        ),
        spacing="3",
        align="center",
    )


def survey_selector(state: AnalyticsState) -> rx.Component:
    """Survey selector for analytics."""
    return rx.box(
        rx.vstack(
            rx.heading("Select Survey", size="5"),
            rx.select(
                placeholder="Choose a survey to analyze...",
                value=state.selected_survey_for_analytics,
                on_change=state.set_selected_survey_for_analytics,
                options=[
                    {"label": "Customer Satisfaction Survey", "value": "survey-1"},
                    {"label": "Employee Feedback", "value": "survey-2"},
                    {"label": "Product Research", "value": "survey-3"},
                ],
            ),
            rx.cond(
                state.selected_survey_for_analytics,
                Button(
                    "Load Analytics",
                    on_click=lambda: state.load_survey_analytics(
                        state.selected_survey_for_analytics
                    ),
                    color_scheme="blue",
                    size="3",
                ),
                rx.text("Please select a survey first", color="gray.500"),
            ),
            spacing="4",
            align="start",
            width="100%",
        ),
        bg="white",
        border_radius="lg",
        border="1px solid",
        border_color="gray.200",
        padding="6",
        width="100%",
    )


def export_jobs_list(state: AnalyticsState) -> rx.Component:
    """List of export jobs."""
    return rx.box(
        rx.vstack(
            rx.heading("Export Jobs", size="5"),
            rx.cond(
                state.export_jobs,
                rx.vstack(
                    *[
                        rx.hstack(
                            rx.text(f"Export {job['export_type']} ({job['format']})"),
                            Badge(
                                job["status"],
                                variant="solid" if job["status"] == "completed" else "outline",
                                color_scheme="green" if job["status"] == "completed" else "blue",
                            ),
                            rx.cond(
                                job["status"] == "completed",
                                Button(
                                    "Download",
                                    size="2",
                                    variant="ghost",
                                    on_click=lambda: None,  # TODO: Implement download
                                ),
                                rx.text(""),
                            ),
                            width="100%",
                            justify="between",
                            align="center",
                        )
                        for job in state.export_jobs
                    ],
                    spacing="3",
                    width="100%",
                ),
                rx.text("No export jobs", color="gray.500"),
            ),
            spacing="4",
            align="start",
            width="100%",
        ),
        bg="white",
        border_radius="lg",
        border="1px solid",
        border_color="gray.200",
        padding="6",
        width="100%",
    )


def analytics_main() -> rx.Component:
    """Main analytics page component."""
    return rx.cond(
        AnalyticsState.analytics_loading,
        rx.center(
            rx.vstack(
                Loading(size="3"), rx.text("Loading analytics...", color="gray.600"), spacing="3"
            ),
            height="400px",
        ),
        rx.vstack(
            analytics_header(),
            rx.cond(
                AnalyticsState.analytics_error,
                Alert(
                    title="Error",
                    description=AnalyticsState.analytics_error,
                    status="error",
                ),
                rx.text(""),
            ),
            rx.grid(
                survey_selector(AnalyticsState),
                export_jobs_list(AnalyticsState),
                columns="2",
                spacing="6",
                width="100%",
            ),
            rx.cond(
                AnalyticsState.survey_analytics,
                rx.vstack(
                    analytics_overview(AnalyticsState),
                    export_controls(AnalyticsState),
                    rx.grid(
                        response_trends_chart(AnalyticsState),
                        question_analytics_section(AnalyticsState),
                        columns="1",
                        spacing="6",
                        width="100%",
                    ),
                    spacing="6",
                    width="100%",
                ),
                rx.center(
                    rx.vstack(
                        rx.icon("bar-chart", size=64, color="gray.300"),
                        rx.text("No analytics data available", font_size="lg", color="gray.500"),
                        rx.text(
                            "Select a survey and load analytics to see insights",
                            color="gray.400",
                        ),
                        spacing="3",
                        align="center",
                    ),
                    height="400px",
                ),
            ),
            spacing="6",
            width="100%",
        ),
    )


def analytics_page() -> rx.Component:
    """Analytics page with proper state management."""
    return rx.vstack(
        analytics_main(),
        spacing="6",
        width="100%",
        padding="6",
    )
