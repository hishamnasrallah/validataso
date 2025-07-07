"""Components for the Survey builder in reflex."""

import reflex as rx
from surveychat_app.models import SurveyQuestion
from surveychat_app.state import AppState, QuestionGenerationState
from surveychat_app.components.design_system import Button, Input, Alert, Badge, BadgeVariant, Loading
import logging
logger = logging.getLogger(__name__)


def survey_builder() -> rx.Component:
    """Get the survey builder interface with top bar and tabs."""
    logger.info("Rendering survey builder")
    return rx.vstack(
        # Top bar with tabs and actions
        top_bar(),
        # Tab content area
        rx.box(
            rx.cond(
                AppState.current_survey_tab == "questions",
                questions_tab(),
                rx.cond(
                    AppState.current_survey_tab == "settings",
                    settings_tab(),
                    rx.cond(
                        AppState.current_survey_tab == "preview",
                        preview_tab(),
                        share_tab(),
                    ),
                ),
            ),
            flex="1",
            width="100%",
            overflow_y="auto",
            padding="1rem",
        ),
        spacing="0",
        height="100vh",
        width="100%",
    )


def top_bar() -> rx.Component:
    """Get the top bar with tabs and action buttons."""
    logger.info("Rendering survey builder top bar")
    return rx.vstack(
        # Tab navigation
        rx.box(
            rx.hstack(
                # Tabs
                tab_button("Questions", "questions", "file-text"),
                tab_button("Settings", "settings", "settings"),
                tab_button("Preview", "preview", "eye"),
                rx.spacer(),
                # Action buttons
                rx.hstack(
                    Button(
                        "Save",
                        left_icon=rx.icon("save", size=14),
                        on_click=QuestionGenerationState.save_current_survey,
                        variant="outline",
                        size="2",
                        color_scheme="blue",
                    ),
                    Button(
                        "Share",
                        left_icon=rx.icon("share-2", size=14),
                        on_click=QuestionGenerationState.toggle_share_section,
                        variant=rx.cond(
                            QuestionGenerationState.share_section_expanded,
                            "solid",
                            "outline",
                        ),
                        size="2",
                        color_scheme="green",
                    ),
                    spacing="2",
                ),
                width="100%",
                align_items="center",
                padding="0 1rem",
            ),
            background=rx.color("gray", 1),
            border_bottom=f"1px solid {rx.color('gray', 6)}",
            width="100%",
        ),
        # Expandable share section
        rx.cond(
            QuestionGenerationState.share_section_expanded,
            share_section(),
            rx.fragment(),
        ),
        spacing="0",
        width="100%",
    )


def tab_button(label: str, tab_id: str, icon: str) -> rx.Component:
    """Get individual tab button."""
    logger.info(f"Rendering tab button: {label} ({tab_id})")
    is_active = AppState.current_survey_tab == tab_id

    return Button(
        rx.hstack(
            rx.icon(icon, size=16),
            rx.text(label, size="2", weight="medium"),
            spacing="2",
            align_items="center",
        ),
        on_click=QuestionGenerationState.set_survey_tab(tab_id),
        variant=rx.cond(is_active, "solid", "ghost"),
        color_scheme=rx.cond(is_active, "blue", "gray"),
        size="2",
        border_radius="6px 6px 0 0",
    )


def share_section() -> rx.Component:
    """Get expandable share section."""
    logger.info("Rendering share section")
    return rx.box(
        rx.vstack(
            rx.heading("Share Survey", size="3", margin_bottom="0.5rem"),
            rx.cond(
                QuestionGenerationState.current_survey.is_published,
                # Published survey sharing options
                rx.vstack(
                    rx.hstack(
                        rx.text("Survey URL:", size="2", weight="medium"),
                        Badge("Live", variant=BadgeVariant.SUCCESS),
                        spacing="2",
                        align_items="center",
                    ),
                    rx.hstack(
                        Input(
                            value=f"https://yourdomain.com/survey/{QuestionGenerationState.current_survey.id}",
                            is_read_only=True,
                            size="2",
                            flex="1",
                        ),
                        Button(
                            "",
                            left_icon=rx.icon("copy", size=14),
                            on_click=QuestionGenerationState.copy_to_clipboard(
                                f"https://yourdomain.com/survey/{QuestionGenerationState.current_survey.id}",
                            ),
                            size="2",
                            variant="outline",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    rx.hstack(
                        Button(
                            "Unpublish",
                            left_icon=rx.icon("eye-off", size=14),
                            on_click=QuestionGenerationState.unpublish_survey,
                            color_scheme="orange",
                            variant="outline",
                            size="2",
                        ),
                        Button(
                            "Email Link",
                            left_icon=rx.icon("mail", size=14),
                            variant="outline",
                            size="2",
                        ),
                        Button(
                            "QR Code",
                            left_icon=rx.icon("qr-code", size=14),
                            variant="outline",
                            size="2",
                        ),
                        spacing="2",
                    ),
                    spacing="3",
                    width="100%",
                ),
                # Unpublished survey
                rx.vstack(
                    rx.text(
                        "Your survey is not published yet.",
                        size="2",
                        color=rx.color("gray", 10),
                    ),
                    Button(
                        "Publish Survey",
                        left_icon=rx.icon("globe", size=14),
                        on_click=QuestionGenerationState.publish_survey,
                        color_scheme="green",
                        size="2",
                    ),
                    spacing="2",
                    align_items="center",
                ),
            ),
            spacing="3",
            width="100%",
        ),
        background=rx.color("blue", 1),
        border_bottom=f"1px solid {rx.color('blue', 6)}",
        padding="1rem",
        width="100%",
    )


def questions_tab() -> rx.Component:
    """Get questions tab content."""
    return rx.vstack(
        # Pending questions approval section (if any)
                    rx.cond(
                QuestionGenerationState.pending_questions_batch.length() > 0 if hasattr(QuestionGenerationState.pending_questions_batch, 'length') else len(QuestionGenerationState.pending_questions_batch) > 0,
                pending_questions_section(),
                rx.fragment(),
            ),
        # Questions list or empty state
        rx.cond(
            QuestionGenerationState.survey_questions.length() > 0 if hasattr(QuestionGenerationState.survey_questions, 'length') else len(QuestionGenerationState.survey_questions) > 0,
            rx.vstack(
                # Action buttons at the top
                rx.hstack(
                    Button(
                        "Add Question",
                        left_icon=rx.icon("plus", size=16),
                        on_click=QuestionGenerationState.add_question(
                            question_text="",
                            question_type="",
                        ),
                        color_scheme="blue",
                        size="2",
                    ),
                    Button(
                        "Export",
                        left_icon=rx.icon("download", size=16),
                        on_click=export_survey,
                        variant="outline",
                        size="2",
                    ),
                    Button(
                        "Reset",
                        left_icon=rx.icon("trash-2", size=16),
                        on_click=QuestionGenerationState.reset_survey,
                        variant="outline",
                        color_scheme="red",
                        size="2",
                    ),
                    spacing="2",
                    margin_bottom="1rem",
                ),
                # Questions
                rx.foreach(
                    QuestionGenerationState.survey_questions.to(list[SurveyQuestion]) if hasattr(QuestionGenerationState.survey_questions, 'to') else QuestionGenerationState.survey_questions,
                    question_editor,
                ),
                spacing="2",
                width="100%",
            ),
            # Empty state with compact add button
            rx.vstack(
                rx.box(
                    rx.vstack(
                        rx.icon("plus", size=48, color=rx.color("gray", 7)),
                        rx.text(
                            "Add a question",
                            size="3",
                            color=rx.color("gray", 9),
                            weight="medium",
                        ),
                        spacing="3",
                        align_items="center",
                        justify="center",
                        cursor="pointer",
                    ),
                    on_click=QuestionGenerationState.add_question(
                        question_text="",
                        question_type="",
                    ),
                    background=rx.color("gray", 2),
                    border=f"2px dashed {rx.color('gray', 6)}",
                    border_radius="12px",
                    padding="3rem 2rem",
                    width="100%",
                    max_width="400px",
                    height="200px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    transition="all 0.2s ease-in-out",
                    _hover={
                        "background": rx.color("gray", 3),
                        "border_color": rx.color("gray", 8),
                    },
                ),
                spacing="2",
                align_items="center",
                justify="center",
                width="100%",
                height="100%",
            ),
        ),
        spacing="4",
        width="100%",
        height="100%",
    )


def pending_questions_section() -> rx.Component:
    """Get component forapproving pending generated questions."""
    return rx.card(
        rx.vstack(
            # Header
            rx.hstack(
                rx.icon("bot", size=20, color=rx.color("purple", 11)),
                rx.heading("AI Generated Questions", size="4", color=rx.color("purple", 11)),
                Badge(
                    f"{QuestionGenerationState.pending_questions_batch.length() if hasattr(QuestionGenerationState.pending_questions_batch, 'length') else len(QuestionGenerationState.pending_questions_batch)} pending",
                    variant=BadgeVariant.INFO,
                ),
                rx.spacer(),
                Button(
                    "Dismiss All",
                    left_icon=rx.icon("x", size=14),
                    on_click=QuestionGenerationState.remove_rejected_questions,
                    variant="outline",
                    size="2",
                    color_scheme="gray",
                ),
                width="100%",
                align_items="center",
            ),
            rx.text(
                "Review and approve the questions generated by AI. You can approve individual questions or use bulk actions.",
                size="2",
                color=rx.color("gray", 11),
                margin_bottom="1rem",
            ),
            # Bulk action buttons
            rx.hstack(
                Button(
                    "Approve All",
                    left_icon=rx.icon("check-check", size=16),
                    on_click=QuestionGenerationState.approve_all_questions,
                    color_scheme="green",
                    size="3",
                ),
                Button(
                    "Reject All",
                    left_icon=rx.icon("circle-x", size=16),
                    on_click=QuestionGenerationState.reject_all_questions,
                    color_scheme="red",
                    variant="outline",
                    size="3",
                ),
                spacing="2",
                margin_bottom="1rem",
            ),
            # Individual pending questions - simplified display
            rx.vstack(
                rx.cond(
                    QuestionGenerationState.pending_questions_batch.length() > 0 if hasattr(QuestionGenerationState.pending_questions_batch, 'length') else len(QuestionGenerationState.pending_questions_batch) > 0,
                    rx.text(
                        f"Found {QuestionGenerationState.pending_questions_batch.length() if hasattr(QuestionGenerationState.pending_questions_batch, 'length') else len(QuestionGenerationState.pending_questions_batch)} AI-generated questions ready for review.",
                        size="2",
                        color=rx.color("gray", 10),
                    ),
                    rx.text(
                        "No pending questions.",
                        size="2",
                        color=rx.color("gray", 10),
                    ),
                ),
                spacing="3",
                width="100%",
            ),
            spacing="3",
            align_items="start",
            width="100%",
        ),
        background=rx.color("purple", 1),
        border=f"1px solid {rx.color('purple', 6)}",
        padding="1.5rem",
        margin_bottom="2rem",
        width="100%",
    )


def pending_question_card(question_data: dict) -> rx.Component:
    """Get pending question card with approve/reject buttons."""
    # Ensure question_data is a dictionary and has required fields
    if not isinstance(question_data, dict):
        return rx.fragment()

    question_id = question_data.get("id", "")
    question_text = question_data.get("question_text", "Untitled Question")
    question_type = question_data.get("question_type", "text")
    description = question_data.get("description", "")
    required = question_data.get("required", False)

    if not question_id:
        return rx.fragment()

    approval_status = QuestionGenerationState.get_approval_status(question_id)

    return rx.card(
        rx.vstack(
            # Question header
            rx.hstack(
                rx.icon("circle-help", size=16, color=rx.color("blue", 11)),
                Badge(
                    question_type,
                    variant=BadgeVariant.INFO,
                ),
                rx.spacer(),
                rx.hstack(
                    rx.cond(
                        approval_status == True,
                        Badge("✅ Approved", variant=BadgeVariant.SUCCESS),
                        rx.cond(
                            approval_status == False,
                            Badge("❌ Rejected", variant=BadgeVariant.ERROR),
                            Badge("⏳ Pending", variant=BadgeVariant.DEFAULT),
                        ),
                    ),
                    spacing="2",
                ),
                width="100%",
                align_items="center",
            ),
            # Question content
            rx.vstack(
                rx.text(
                    question_text,
                    size="3",
                    weight="medium",
                    color=rx.color("gray", 12),
                ),
                rx.cond(
                    description != "",
                    rx.text(
                        description,
                        size="2",
                        color=rx.color("gray", 10),
                    ),
                    rx.fragment(),
                ),
                spacing="1",
                align_items="start",
                width="100%",
            ),
            # Question metadata
            rx.hstack(
                rx.cond(
                    required,
                    Badge("Required", variant=BadgeVariant.ERROR),
                    Badge("Optional", variant=BadgeVariant.DEFAULT),
                ),
                rx.cond(
                    question_type == "rating",
                    rx.text(
                        f"Scale: {question_data.get('min_value', 1)}-{question_data.get('max_value', 5)}",
                        size="1",
                        color=rx.color("gray", 9),
                    ),
                    rx.fragment(),
                ),
                rx.spacer(),
                spacing="2",
                width="100%",
                align_items="center",
            ),
            # Action buttons
            rx.hstack(
                Button(
                    "Approve",
                    left_icon=rx.icon("thumbs-up", size=14),
                    on_click=lambda: QuestionGenerationState.approve_question(question_id),
                    variant=rx.cond(approval_status == True, "solid", "outline"),
                    color_scheme="green",
                    size="2",
                    disabled=approval_status == True,
                ),
                Button(
                    "Reject",
                    left_icon=rx.icon("thumbs-down", size=14),
                    on_click=lambda: QuestionGenerationState.reject_question(question_id),
                    variant=rx.cond(approval_status == False, "solid", "outline"),
                    color_scheme="red",
                    size="2",
                    disabled=approval_status == False,
                ),
                Button(
                    "Edit",
                    left_icon=rx.icon("pencil", size=14),
                    variant="outline",
                    size="2",
                    disabled=True,  # TODO: Implement edit functionality
                ),
                spacing="2",
                width="100%",
                justify="end",
            ),
            spacing="3",
            align_items="start",
            width="100%",
        ),
        background=rx.cond(
            approval_status == True,
            rx.color("green", 1),
            rx.cond(
                approval_status == False,
                rx.color("red", 1),
                rx.color("gray", 1),
            ),
        ),
        border=rx.cond(
            approval_status == True,
            f"1px solid {rx.color('green', 6)}",
            rx.cond(
                approval_status == False,
                f"1px solid {rx.color('red', 6)}",
                f"1px solid {rx.color('gray', 6)}",
            ),
        ),
        padding="1rem",
        width="100%",
    )


def settings_tab() -> rx.Component:
    """Get settings tab content component."""
    return rx.vstack(
        rx.heading("Survey Settings", size="4", margin_bottom="1rem"),
        rx.vstack(
            # Basic settings
            rx.vstack(
                rx.text("Basic Information", weight="bold", size="3"),
                Input(
                    placeholder="Survey Title",
                    value=QuestionGenerationState.current_survey.title,
                    on_change=QuestionGenerationState.set_survey_title,
                    size="lg",
                    width="100%",
                ),
                rx.text_area(
                    placeholder="Survey Description",
                    value=QuestionGenerationState.current_survey.description,
                    on_change=QuestionGenerationState.set_survey_description,
                    rows="3",
                    width="100%",
                ),
                spacing="2",
                width="100%",
            ),
            # Welcome page settings
            rx.vstack(
                rx.text("Welcome Page", weight="bold", size="3"),
                Input(
                    placeholder="Welcome Title",
                    value=QuestionGenerationState.current_survey.welcome_title,
                    on_change=QuestionGenerationState.set_survey_welcome_title,
                    size="lg",
                    width="100%",
                ),
                rx.text_area(
                    placeholder="Welcome Message",
                    value=QuestionGenerationState.current_survey.welcome_message,
                    on_change=QuestionGenerationState.set_survey_welcome_message,
                    rows="4",
                    width="100%",
                ),
                spacing="2",
                width="100%",
            ),
            # Thank you page
            rx.vstack(
                rx.text("Thank You Page", weight="bold", size="3"),
                rx.text_area(
                    placeholder="Thank You Message",
                    value=QuestionGenerationState.current_survey.thank_you_message,
                    on_change=QuestionGenerationState.set_survey_thank_you_message,
                    rows="3",
                    width="100%",
                ),
                spacing="2",
                width="100%",
            ),
            spacing="4",
            width="100%",
            max_width="600px",
        ),
        spacing="0",
        width="100%",
        align_items="start",
    )


def preview_tab() -> rx.Component:
    """Get preview tab content component."""
    return rx.vstack(
        rx.heading("Survey Preview", size="4", margin_bottom="1rem"),
        rx.box(
            rx.cond(
                QuestionGenerationState.survey_questions.length() > 0 if hasattr(QuestionGenerationState.survey_questions, 'length') else len(QuestionGenerationState.survey_questions) > 0,
                # Show real survey preview
                rx.vstack(
                    # Survey header
                    rx.vstack(
                        rx.heading(
                            QuestionGenerationState.current_survey.title,
                            size="5",
                            text_align="center",
                        ),
                        rx.cond(
                            QuestionGenerationState.current_survey.description != "",
                            rx.text(
                                QuestionGenerationState.current_survey.description,
                                size="3",
                                color=rx.color("gray", 11),
                                text_align="center",
                            ),
                            rx.fragment(),
                        ),
                        rx.cond(
                            QuestionGenerationState.current_survey.welcome_message != "",
                            rx.text(
                                QuestionGenerationState.current_survey.welcome_message,
                                size="2",
                                color=rx.color("gray", 10),
                                text_align="center",
                            ),
                            rx.fragment(),
                        ),
                        spacing="2",
                        width="100%",
                        margin_bottom="2rem",
                        padding="1rem",
                        background=rx.color("blue", 1),
                        border_radius="8px",
                    ),
                    # Questions preview
                    rx.vstack(
                        rx.foreach(
                            QuestionGenerationState.survey_questions.to(list[SurveyQuestion]) if hasattr(QuestionGenerationState.survey_questions, 'to') else QuestionGenerationState.survey_questions,
                            lambda question, idx: preview_question(question, idx + 1),
                        ),
                        spacing="3",
                        width="100%",
                    ),
                    # Thank you message
                    rx.cond(
                        QuestionGenerationState.current_survey.thank_you_message != "",
                        rx.box(
                            rx.text("Thank You", size="4", weight="bold", text_align="center"),
                            rx.text(
                                QuestionGenerationState.current_survey.thank_you_message,
                                size="2",
                                text_align="center",
                            ),
                            padding="1rem",
                            background=rx.color("green", 1),
                            border_radius="8px",
                            margin_top="2rem",
                            width="100%",
                        ),
                        rx.fragment(),
                    ),
                    spacing="2",
                    width="100%",
                ),
                # Empty state
                rx.vstack(
                    rx.icon("eye-off", size=48, color=rx.color("gray", 8)),
                    rx.text("No questions to preview", size="3", color=rx.color("gray", 10)),
                    rx.text(
                        "Add some questions to see the survey preview",
                        size="2",
                        color=rx.color("gray", 9),
                    ),
                    spacing="2",
                    align_items="center",
                    padding="4rem",
                ),
            ),
            border=f"1px solid {rx.color('gray', 6)}",
            border_radius="8px",
            padding="2rem",
            width="100%",
            max_width="600px",
            max_height="70vh",
            overflow_y="auto",
        ),
        spacing="0",
        width="100%",
        align_items="start",
    )


def preview_question(question: SurveyQuestion, number: int) -> rx.Component:
    """Get preview a single question in the survey preview."""
    return rx.box(
        rx.vstack(
            # Question number and text
            rx.hstack(
                Badge(f"Q{number}", variant=BadgeVariant.INFO),
                rx.text(question.question_text, size="3", weight="medium", flex="1"),
                rx.cond(question.required, rx.text("*", color="red", size="3"), rx.fragment()),
                width="100%",
                align_items="start",
                spacing="2",
            ),
            # Question description
            rx.cond(
                question.description != "",
                rx.text(question.description, size="2", color=rx.color("gray", 10)),
                rx.fragment(),
            ),
            # Question input preview based on type
            rx.cond(
                question.question_type == "text",
                Input(placeholder="Your answer here...", disabled=True, width="100%"),
                rx.cond(
                    question.question_type == "rating",
                    rx.hstack(
                        rx.text(
                            rx.cond(question.min_value, question.min_value.to_string(), "1"),
                            size="2",
                        ),
                        rx.text("●●●●●", size="3", color=rx.color("gray", 6)),  # Rating dots
                        rx.text(
                            rx.cond(question.max_value, question.max_value.to_string(), "5"),
                            size="2",
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    rx.cond(
                        question.question_type == "multiple_choice",
                        rx.vstack(
                            rx.text("○ Option 1", size="2", color=rx.color("gray", 9)),
                            rx.text("○ Option 2", size="2", color=rx.color("gray", 9)),
                            rx.text("○ Option 3", size="2", color=rx.color("gray", 9)),
                            spacing="1",
                            align_items="start",
                        ),
                        rx.cond(
                            question.question_type == "yes_no",
                            rx.hstack(
                                rx.text("○ Yes", size="2", color=rx.color("gray", 9)),
                                rx.text("○ No", size="2", color=rx.color("gray", 9)),
                                spacing="3",
                                align_items="center",
                            ),
                            # Default fallback
                            Input(placeholder="Answer...", disabled=True, width="100%"),
                        ),
                    ),
                ),
            ),
            spacing="2",
            align_items="start",
            width="100%",
        ),
        padding="1rem",
        border=f"1px solid {rx.color('gray', 5)}",
        border_radius="8px",
        background=rx.color("gray", 1),
        width="100%",
    )


def share_tab() -> rx.Component:
    """Get share tab content component."""
    return rx.vstack(
        rx.heading("Share Survey", size="4", margin_bottom="1rem"),
        rx.box(
            share_section(),
            width="100%",
            max_width="600px",
        ),
        spacing="0",
        width="100%",
        align_items="start",
    )


def question_editor(question: SurveyQuestion) -> rx.Component:
    """Get individual question editor component with enhanced features."""
    question_index = question.ordinal - 1  # Convert to 0-based index

    return rx.card(
        rx.vstack(
            # Question header
            rx.vstack(
                rx.hstack(
                    rx.heading(f"Question {question.ordinal}", size="3", flex="1"),
                    Button(
                        "🗑️",
                        on_click=lambda: QuestionGenerationState.delete_question(question_index),
                        variant="outline",
                        color_scheme="red",
                        size="2",
                        flex_shrink="0",
                    ),
                    width="100%",
                    align_items="center",
                    spacing="2",
                ),
                rx.hstack(
                    rx.cond(
                        question.required,
                        Badge("Required", variant=BadgeVariant.ERROR),
                        Badge("Optional", variant=BadgeVariant.DEFAULT),
                    ),
                    Badge(
                        question.question_type.replace("_", " ").title(),
                        variant=BadgeVariant.INFO,
                    ),
                    # Show routing badge if question has conditions
                    rx.cond(
                        (question.conditions is not None)
                        & (question.conditions.length() > 0 if hasattr(question.conditions, 'length') else len(question.conditions) > 0),
                        Badge(
                            rx.hstack(
                                rx.icon("git-branch", size=12),
                                rx.cond(
                                    (question.conditions is not None)
                                    & (question.conditions.length() == 1),
                                    "1 routing rule",
                                    f"{rx.cond(question.conditions is not None, question.conditions.length(), 0)} routing rules",
                                ),
                                spacing="1",
                                align_items="center",
                            ),
                            variant=BadgeVariant.INFO,
                        ),
                        rx.fragment(),
                    ),
                    spacing="2",
                    wrap="wrap",
                ),
                width="100%",
                spacing="2",
            ),
            # Question content
            rx.vstack(
                # Question text
                rx.text_area(
                    value=question.question_text,
                    placeholder="Question text...",
                    rows="2",
                    width="100%",
                    on_blur=lambda text: QuestionGenerationState.update_question_text(
                        question_index,
                        text,
                    ),
                ),
                # Description/help text
                                    Input(
                        value=question.description,
                        placeholder="Description or help text (optional)",
                        width="100%",
                        on_change=lambda desc: QuestionGenerationState.update_question_description(
                            question_index,
                            desc,
                        ),
                    ),
                # Question type and settings
                rx.vstack(
                    rx.select(
                        ["multiple_choice", "text", "rating", "yes_no", "email", "number"],
                        value=question.question_type,
                        placeholder="Question type",
                        width="100%",
                        on_change=lambda qtype: QuestionGenerationState.update_question_type(
                            question_index,
                            qtype,
                        ),
                    ),
                    rx.checkbox(
                        "Required",
                        checked=question.required,
                        on_change=lambda checked: QuestionGenerationState.update_question_required(
                            question_index,
                            checked,
                        ),
                    ),
                    spacing="2",
                    width="100%",
                ),
                # Type-specific options
                rx.cond(
                    question.question_type == "multiple_choice",
                    # Multiple choice options
                    rx.vstack(
                        rx.text("Multiple Choice Options:", weight="bold", size="2"),
                        rx.cond(
                            question.options.length() > 0,
                            rx.vstack(
                                rx.foreach(
                                    question.options.to(list[str]) if hasattr(question.options, 'to') else question.options,
                                    lambda option, idx=question_index: option_editor(
                                        option,
                                        idx,
                                    ),
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            rx.text("No options added yet", color=rx.color("gray", 11), size="2"),
                        ),
                        rx.button(
                            "➕ Add Option",
                            on_click=lambda: QuestionGenerationState.add_question_option(
                                question_index,
                                "New option",
                            ),
                            variant="outline",
                            size="1",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                ),
                rx.cond(
                    question.question_type == "rating",
                    # Rating scale settings
                    rx.vstack(
                        rx.text("Rating scale:", weight="bold", size="2"),
                        rx.hstack(
                            rx.vstack(
                                rx.text("Min", size="1", color=rx.color("gray", 11)),
                                Input(
                                    value=rx.cond(question.min_value, str(question.min_value), "1"),
                                    placeholder="1",
                                    width="60px",
                                    type="number",
                                    on_change=lambda val: QuestionGenerationState.handle_number_input(
                                        question_index,
                                        val,
                                        "min_value",
                                    ),
                                ),
                                spacing="1",
                                align_items="center",
                            ),
                            rx.text("to", size="2", color=rx.color("gray", 9)),
                            rx.vstack(
                                rx.text("Max", size="1", color=rx.color("gray", 11)),
                                Input(
                                    value=rx.cond(question.max_value, str(question.max_value), "5"),
                                    placeholder="5",
                                    width="60px",
                                    type="number",
                                    on_change=lambda val: QuestionGenerationState.handle_number_input(
                                        question_index,
                                        val,
                                        "max_value",
                                    ),
                                ),
                                spacing="1",
                                align_items="center",
                            ),
                            spacing="3",
                            align_items="end",
                            justify="start",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                ),
                # Question routing logic section
                rx.cond(
                    (question.conditions is not None)
                    & (question.conditions != [])
                    & (question.conditions.length() > 0),
                    rx.vstack(
                        rx.text(
                            "Conditional Navigation",
                            weight="bold",
                            size="2",
                            color=rx.color("purple", 11),
                        ),
                        rx.vstack(
                            rx.foreach(
                                iterable=rx.cond(
                                    question.conditions is not None,
                                    question.conditions.to(list[dict]),
                                    [],
                                ),
                                render_fn=lambda condition, idx: routing_condition_display(
                                    condition,
                                    question_index,
                                    idx,
                                ),
                            ),
                            spacing="2",
                            width="100%",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    rx.fragment(),
                ),
                # Add routing condition button
                Button(
                    "Add Routing Rule",
                    left_icon=rx.icon("plus", size=14),
                    on_click=QuestionGenerationState.add_routing_condition(question_index),
                    variant="outline",
                    size="2",
                    color_scheme="purple",
                ),
                spacing="3",
                width="100%",
            ),
            spacing="3",
            width="100%",
        ),
        background=rx.color("gray", 1),
        border=f"1px solid {rx.color('gray', 6)}",
        border_radius="8px",
        padding="1rem",
        width="100%",
    )


def routing_condition_display(
    condition: dict,
    question_index: int,
    condition_index: int,
) -> rx.Component:
    """Display a routing condition in a readable format."""
    return rx.box(
        rx.hstack(
            # Condition summary
            rx.vstack(
                rx.text(
                    rx.cond(
                        condition.get("action") == "end_survey",
                        f"If answer is '{condition.get('answer_value', '...')}' → End survey",
                        rx.cond(
                            condition.get("action") == "skip_to_question",
                            f"If answer is '{condition.get('answer_value', '...')}' → Skip to question {condition.get('target_question_id', '...')}",
                            f"If answer is '{condition.get('answer_value', '...')}' → {condition.get('action', 'Unknown action')}",
                        ),
                    ),
                    size="2",
                    weight="medium",
                    color=rx.color("purple", 11),
                ),
                rx.cond(
                    condition.get("end_message"),
                    rx.text(
                        f"Message: {condition.get('end_message', '')}",
                        size="1",
                        color=rx.color("gray", 10),
                    ),
                    rx.fragment(),
                ),
                spacing="1",
                align_items="start",
                flex="1",
            ),
            # Edit/Delete buttons
            rx.hstack(
                Button(
                    "",
                    left_icon=rx.icon("pencil", size=12),
                    on_click=lambda: QuestionGenerationState.update_routing_condition_trigger(
                        question_index,
                        condition_index,
                        "",
                    ),
                    variant="outline",
                    size="2",
                    color_scheme="purple",
                ),
                Button(
                    "",
                    left_icon=rx.icon("trash-2", size=12),
                    on_click=lambda: QuestionGenerationState.delete_routing_condition(
                        question_index,
                        condition_index,
                    ),
                    variant="outline",
                    size="2",
                    color_scheme="red",
                ),
                spacing="1",
            ),
            width="100%",
            align_items="center",
            spacing="2",
        ),
        padding="0.5rem",
        background=rx.color("white"),
        border=f"1px solid {rx.color('purple', 4)}",
        border_radius="4px",
        width="100%",
    )


def option_editor(option: str, question_index: int) -> rx.Component:
    """Editor for individual multiple choice options."""
    return rx.hstack(
        Input(
            value=option,
            placeholder="Option text",
            flex="1",
            size="2",
            # Note: We'll need to add option editing functionality
        ),
        Button(
            "❌",
            variant="outline",
            color_scheme="red",
            size="2",
            # Note: We'll need to add option deletion functionality
        ),
        spacing="1",
        width="100%",
    )


def save_survey() -> rx.Component:
    """Save survey to API."""
    # This would call the API to save the survey
    # For now, just show a success message
    return rx.toast.success("Survey saved successfully!")


def export_survey() -> rx.Component:
    """Export survey as JSON."""
    # This would trigger a download of the survey JSON
    # For now, just show the JSON in a modal or toast
    return rx.toast.info("Export functionality coming soon!")
