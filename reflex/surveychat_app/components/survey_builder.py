import reflex as rx
from ..state import AppState, Question
import json

def survey_builder() -> rx.Component:
    """Survey builder interface with top bar and tabs"""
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
                        share_tab()
                    )
                )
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
    """Top bar with tabs and action buttons"""
    return rx.vstack(
        # Tab navigation
        rx.box(
            rx.hstack(
                # Tabs
                tab_button("Questions", "questions", "file-text"),
                tab_button("Settings", "settings", "settings"),
                tab_button("Preview", "preview", "eye"),
                tab_button("Share", "share", "share-2"),
                
                rx.spacer(),
                
                # Action buttons
                rx.hstack(
                    rx.button(
                        rx.icon("save", size=14),
                        "Save",
                        on_click=AppState.save_current_survey,
                        variant="outline",
                        size="2",
                        color_scheme="blue",
                    ),
                    
                    rx.button(
                        rx.icon("share-2", size=14),
                        "Share",
                        on_click=AppState.toggle_share_section,
                        variant=rx.cond(AppState.share_section_expanded, "solid", "outline"),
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
            AppState.share_section_expanded,
            share_section(),
            rx.fragment(),
        ),
        
        spacing="0",
        width="100%",
    )

def tab_button(label: str, tab_id: str, icon: str) -> rx.Component:
    """Individual tab button"""
    is_active = AppState.current_survey_tab == tab_id
    
    return rx.button(
        rx.hstack(
            rx.icon(icon, size=16),
            rx.text(label, size="2", weight="medium"),
            spacing="2",
            align_items="center",
        ),
        on_click=lambda: AppState.set_survey_tab(tab_id),
        variant=rx.cond(is_active, "solid", "ghost"),
        color_scheme=rx.cond(is_active, "blue", "gray"),
        size="2",
        border_radius="6px 6px 0 0",
    )

def share_section() -> rx.Component:
    """Expandable share section"""
    return rx.box(
        rx.vstack(
            rx.heading("Share Survey", size="3", margin_bottom="0.5rem"),
            
            rx.cond(
                AppState.current_survey.is_published,
                # Published survey sharing options
                rx.vstack(
                    rx.hstack(
                        rx.text("Survey URL:", size="2", weight="medium"),
                        rx.badge("Live", color_scheme="green", size="1"),
                        spacing="2",
                        align_items="center",
                    ),
                    
                    rx.hstack(
                        rx.input(
                            value=f"https://yourdomain.com/survey/{AppState.current_survey.id}",
                            is_read_only=True,
                            size="2",
                            flex="1",
                        ),
                        rx.button(
                            rx.icon("copy", size=14),
                            on_click=lambda: AppState.copy_to_clipboard(f"https://yourdomain.com/survey/{AppState.current_survey.id}"),
                            size="2",
                            variant="outline",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    
                    rx.hstack(
                        rx.button(
                            rx.icon("eye-off", size=14),
                            "Unpublish",
                            on_click=AppState.unpublish_survey,
                            color_scheme="orange",
                            variant="outline",
                            size="2",
                        ),
                        rx.button(
                            rx.icon("mail", size=14),
                            "Email Link",
                            variant="outline",
                            size="2",
                        ),
                        rx.button(
                            rx.icon("qr-code", size=14),
                            "QR Code",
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
                    rx.text("Your survey is not published yet.", size="2", color=rx.color("gray", 10)),
                    rx.button(
                        rx.icon("globe", size=14),
                        "Publish Survey",
                        on_click=AppState.publish_survey,
                        color_scheme="green",
                        size="2",
                    ),
                    spacing="2",
                    align_items="center",
                )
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
    """Questions tab content"""
    return rx.vstack(
        # Questions list or empty state
        rx.cond(
            AppState.survey_questions.length() > 0,
            rx.vstack(
                # Action buttons at the top
                rx.hstack(
                    rx.button(
                        rx.icon("plus", size=16),
                        "Add Question",
                        on_click=AppState.add_question,
                        color_scheme="blue",
                        size="2",
                    ),
                    rx.button(
                        rx.icon("download", size=16),
                        "Export",
                        on_click=export_survey,
                        variant="outline",
                        size="2",
                    ),
                    rx.button(
                        rx.icon("trash-2", size=16),
                        "Reset",
                        on_click=AppState.reset_survey,
                        variant="outline",
                        color_scheme="red",
                        size="2",
                    ),
                    spacing="2",
                    margin_bottom="1rem",
                ),
                
                # Questions
                rx.foreach(
                    AppState.survey_questions,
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
                        rx.text("Add a question", size="3", color=rx.color("gray", 9), weight="medium"),
                        spacing="3",
                        align_items="center",
                        justify="center",
                        cursor="pointer",
                    ),
                    on_click=AppState.add_question,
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
        
        spacing="0",
        width="100%",
        height="100%",
    )

def settings_tab() -> rx.Component:
    """Settings tab content"""
    return rx.vstack(
        rx.heading("Survey Settings", size="4", margin_bottom="1rem"),
        
        rx.vstack(
            # Basic settings
            rx.vstack(
                rx.text("Basic Information", weight="bold", size="3"),
                rx.input(
                    placeholder="Survey Title",
                    value=AppState.current_survey.title,
                    size="3",
                    width="100%",
                ),
                rx.text_area(
                    placeholder="Survey Description",
                    value=AppState.current_survey.description,
                    rows="3",
                    width="100%",
                ),
                spacing="2",
                width="100%",
            ),
            
            # Welcome page settings
            rx.vstack(
                rx.text("Welcome Page", weight="bold", size="3"),
                rx.input(
                    placeholder="Welcome Title",
                    value=AppState.current_survey.welcome_title,
                    size="3",
                    width="100%",
                ),
                rx.text_area(
                    placeholder="Welcome Message",
                    value=AppState.current_survey.welcome_message,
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
                    value=AppState.current_survey.thank_you_message,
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
    """Preview tab content"""
    return rx.vstack(
        rx.heading("Survey Preview", size="4", margin_bottom="1rem"),
        
        rx.box(
            rx.vstack(
                # Preview content would go here
                rx.text("Survey preview coming soon...", size="3", color=rx.color("gray", 10)),
                spacing="2",
            ),
            border=f"1px solid {rx.color('gray', 6)}",
            border_radius="8px",
            padding="2rem",
            width="100%",
            max_width="600px",
        ),
        
        spacing="0",
        width="100%",
        align_items="start",
    )

def share_tab() -> rx.Component:
    """Share tab content"""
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

def question_editor(question: Question) -> rx.Component:
    """Individual question editor component with enhanced features"""
    question_index = question.ordinal - 1  # Convert to 0-based index
    
    return rx.card(
        rx.vstack(
            # Question header
            rx.vstack(
                rx.hstack(
                    rx.heading(f"Question {question.ordinal}", size="3", flex="1"),
                    rx.button(
                        "🗑️",
                        on_click=lambda: AppState.delete_question(question_index),
                        variant="ghost",
                        color_scheme="red",
                        size="1",
                        flex_shrink="0",
                    ),
                    width="100%",
                    align_items="center",
                    spacing="2",
                ),
                rx.hstack(
                    rx.cond(
                        question.required,
                        rx.badge("Required", color_scheme="red", size="1"),
                        rx.badge("Optional", color_scheme="gray", size="1"),
                    ),
                    rx.badge(question.question_type.replace("_", " ").title(), color_scheme="blue", size="1"),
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
                    on_blur=lambda text: AppState.update_question_text(question_index, text),
                ),
                
                # Description/help text
                rx.input(
                    value=question.description,
                    placeholder="Description or help text (optional)",
                    width="100%",
                    on_blur=lambda desc: AppState.update_question_description(question_index, desc),
                ),
                
                # Question type and settings
                rx.vstack(
                    rx.select(
                        ["multiple_choice", "text", "rating", "yes_no", "email", "number"],
                        value=question.question_type,
                        placeholder="Question type",
                        width="100%",
                        on_change=lambda qtype: AppState.update_question_type(question_index, qtype),
                    ),
                    rx.checkbox(
                        "Required",
                        checked=question.required,
                        on_change=lambda checked: AppState.update_question_required(question_index, checked),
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
                                    question.options,
                                    lambda option, idx=question_index: option_editor(option, idx),
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            rx.text("No options added yet", color=rx.color("gray", 11), size="2"),
                        ),
                        rx.button(
                            "➕ Add Option",
                            on_click=lambda: AppState.add_question_option(question_index, "New option"),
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
                                rx.input(
                                    value=rx.cond(question.min_value, str(question.min_value), "1"),
                                    placeholder="1",
                                    width="60px",
                                    type="number",
                                    on_blur=lambda val: AppState.handle_number_input(question_index, val, "min_value"),
                                ),
                                spacing="1",
                                align_items="center",
                            ),
                            rx.text("to", size="2", color=rx.color("gray", 9)),
                            rx.vstack(
                                rx.text("Max", size="1", color=rx.color("gray", 11)),
                                rx.input(
                                    value=rx.cond(question.max_value, str(question.max_value), "5"),
                                    placeholder="5", 
                                    width="60px",
                                    type="number",
                                    on_blur=lambda val: AppState.handle_number_input(question_index, val, "max_value"),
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
                
                spacing="2",
                width="100%",
            ),
            
            spacing="3",
            width="100%",
        ),
        margin_bottom="1rem",
    )

def option_editor(option: str, question_index: int) -> rx.Component:
    """Editor for individual multiple choice options"""
    return rx.hstack(
        rx.input(
            value=option,
            placeholder="Option text",
            flex="1",
            size="1",
            # Note: We'll need to add option editing functionality
        ),
        rx.button(
            "❌",
            variant="ghost",
            color_scheme="red",
            size="1",
            # Note: We'll need to add option deletion functionality
        ),
        spacing="1",
        width="100%",
    )

def save_survey():
    """Save survey to API"""
    # This would call the API to save the survey
    # For now, just show a success message
    return rx.toast.success("Survey saved successfully!")

def export_survey():
    """Export survey as JSON"""
    # This would trigger a download of the survey JSON
    # For now, just show the JSON in a modal or toast
    return rx.toast.info("Export functionality coming soon!") 