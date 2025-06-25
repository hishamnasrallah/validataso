import reflex as rx
from surveychat_app.state import AppState, DebugLog
import json


def debug_panel() -> rx.Component:
    """Debug panel for development."""
    return rx.cond(
        AppState.show_debug,
        rx.card(
            rx.vstack(
                rx.hstack(
                    rx.heading("🔧 Debug Panel", size="4"),
                    rx.spacer(),
                    rx.button(
                        "✕",
                        on_click=AppState.toggle_debug,
                        variant="ghost",
                        size="1",
                    ),
                    width="100%",
                    align_items="center",
                ),
                rx.hstack(
                    # Session State
                    rx.vstack(
                        rx.heading("Session State", size="3"),
                        rx.code_block(
                            get_debug_state_json(),
                            language="json",
                            width="100%",
                        ),
                        rx.button(
                            "Clear Debug Logs",
                            on_click=AppState.clear_debug_logs,
                            variant="outline",
                            size="1",
                            width="100%",
                        ),
                        spacing="2",
                        flex="1",
                    ),
                    # Recent Logs
                    rx.vstack(
                        rx.heading("Recent Logs", size="3"),
                        rx.scroll_area(
                            rx.vstack(
                                rx.foreach(
                                    AppState.debug_logs,
                                    debug_log_entry,
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            height="200px",
                            width="100%",
                        ),
                        spacing="2",
                        flex="1",
                    ),
                    spacing="4",
                    width="100%",
                ),
                spacing="3",
                width="100%",
            ),
            margin="1rem 0",
            padding="1rem",
        ),
        # Debug toggle button when panel is hidden
        rx.button(
            "🔧 Debug",
            on_click=AppState.toggle_debug,
            variant="ghost",
            size="1",
            position="fixed",
            bottom="1rem",
            right="1rem",
            z_index="1000",
        ),
    )


def debug_log_entry(log: DebugLog) -> rx.Component:
    """Individual debug log entry"""
    return rx.box(
        rx.vstack(
            rx.text(
                f"[{log.timestamp}] {log.message}",
                font_size="0.75rem",
                font_family="monospace",
            ),
            rx.cond(
                log.data != None,
                rx.code_block(
                    rx.cond(
                        log.data != None,
                        log.data.to_string(),
                        "{}",
                    ),
                    language="json",
                    font_size="0.7rem",
                    width="100%",
                ),
            ),
            spacing="1",
            align_items="start",
            width="100%",
        ),
        padding="0.5rem",
        border=f"1px solid {rx.color('gray', 6)}",
        border_radius="4px",
        background=rx.color("gray", 2),
        width="100%",
    )


def get_debug_state_json() -> str:
    """Get debug state as JSON string"""
    return json.dumps(
        {
            "is_authenticated": "AppState.is_authenticated",
            "current_survey_id": "AppState.current_survey_id",
            "survey_topic": "AppState.survey_topic",
            "chat_history_count": "len(AppState.chat_history)",
            "survey_questions_count": "len(AppState.survey_questions)",
            "debug_logs_count": "len(AppState.debug_logs)",
            "pending_questions_count": "len(AppState.pending_questions)",
            "current_question_index": "AppState.current_question_index",
            "approval_mode": "AppState.approval_mode",
            "processing": "AppState.processing",
        },
        indent=2,
    )
