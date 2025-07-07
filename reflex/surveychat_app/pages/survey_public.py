import datetime
import uuid
from typing import Any

import reflex as rx

from surveychat_app.db.session import get_db
from surveychat_app.schemas.response import ResponseCreate
from surveychat_app.schemas.survey import Survey, SurveyQuestion
from surveychat_app.services import response_service, survey_service
from surveychat_app.state import AppState
from surveychat_app.components.design_system import Input, Button, Alert, Badge, Loading
import logging
logger = logging.getLogger(__name__)

class PublicSurveyState(AppState):
    """Provide public survey state."""

    current_public_survey: Survey = Survey(
        id=uuid.uuid4(),
        user_id=uuid.uuid4(),
        created_at=datetime.datetime.now(tz=datetime.UTC),
        status="draft",
        questions=[],
        meta_prompt="",
    )
    current_public_questions: list[SurveyQuestion] = []
    survey_responses: dict[str, Any] = {}
    public_question_index: int = -1
    public_survey_completed: bool = False
    survey_not_found: bool = False
    respondent_name: str = ""
    respondent_email: str = ""
    
    def load_public_survey(self, public_survey_id: str = ""):
        """Load public survey data from API"""
        logger.info(f"Loading public survey: {public_survey_id}")
        # Handle case where public_survey_id might be passed from route or not at all
        if not public_survey_id:
            # Try to get public_survey_id from the router state if available
            try:
                router = rx.state.get_state("RouterState")
                if router and hasattr(router, "page") and hasattr(router.page, "params"):
                    public_survey_id = router.page.params.get("public_survey_id", "")
            except:
                public_survey_id = ""

        if not public_survey_id:
            self.survey_not_found = True
            logger.warning("No survey ID provided")
            return

        try:
            # Get database session
            db = next(get_db())

            try:
                # Get survey by ID directly
                survey = survey_service.get_survey(db, public_survey_id)

                if not survey:
                    self.survey_not_found = True
                    logger.warning(f"Survey {public_survey_id} not found")
                    return

                # Check if survey is published
                if not survey.is_published:
                    self.survey_not_found = True
                    logger.warning(f"Survey {public_survey_id} is not published")
                    return

                # Load survey data
                self.current_public_survey = Survey(
                    id=str(survey.id),
                    title=survey.title,
                    description=survey.description or "",
                    welcome_title=survey.welcome_title or "",
                    welcome_message=survey.welcome_message or "",
                    thank_you_message=survey.thank_you_message or "",
                    topic=survey.topic or "",
                    is_published=survey.is_published,
                )

                # Load questions from survey service
                questions = survey_service.get_survey_questions(db, public_survey_id)

                self.current_public_questions = [
                    SurveyQuestion(
                        id=str(q.id),
                        question_text=q.question_text,
                        question_type=q.question_type,
                        ordinal=q.ordinal,
                        required=q.required,
                        options=q.options or [],
                        min_value=q.min_value,
                        max_value=q.max_value,
                    )
                    for q in questions
                ]

                # Sort questions by ordinal
                self.current_public_questions.sort(key=lambda x: x.ordinal)

                # Reset state
                self.public_question_index = -1  # Start with welcome screen
                self.survey_responses = {}
                self.public_survey_completed = False
                self.survey_not_found = False
                
                logger.info(f"Successfully loaded public survey: {public_survey_id} with {len(self.current_public_questions)} questions")
                
            finally:
                db.close()

        except Exception as e:
            self.survey_not_found = True
            logger.error(f"Error loading survey {public_survey_id}: {str(e)}")
    
    def set_response(self, question_id: str, value: Any):
        """Set response for a question"""
        logger.info(f"Setting response for question {question_id}: {value}")
        self.survey_responses[question_id] = value
    
    def next_question(self):
        """Move to next question"""
        logger.info(f"Moving to next question from {self.public_question_index}")
        if self.public_question_index < len(self.current_public_questions) - 1:
            self.public_question_index += 1
            logger.info(f"Now on question {self.public_question_index}")
    
    def prev_question(self):
        """Move to previous question"""
        logger.info(f"Moving to previous question from {self.public_question_index}")
        if self.public_question_index > 0:
            self.public_question_index -= 1
            logger.info(f"Now on question {self.public_question_index}")
    
    def set_respondent_name(self, value: str):
        """Set respondent name"""
        logger.info(f"Setting respondent name: {value}")
        self.respondent_name = value
    
    def set_respondent_email(self, value: str):
        """Set respondent email"""
        logger.info(f"Setting respondent email: {value}")
        self.respondent_email = value
    
    def toggle_checkbox_option(self, question_id: str, option: str):
        """Toggle checkbox option in response"""
        logger.info(f"Toggling checkbox option for question {question_id}: {option}")
        current_responses = self.survey_responses.get(question_id, [])
        if option in current_responses:
            current_responses.remove(option)
            logger.info(f"Removed option {option} from question {question_id}")
        else:
            current_responses.append(option)
            logger.info(f"Added option {option} to question {question_id}")
        self.survey_responses[question_id] = current_responses
    
    def submit_survey_response(self):
        """Submit the completed survey response using direct function calls"""
        logger.info("Submitting survey response")
        try:
            # Use direct function calls instead of HTTP requests to avoid deadlocks

            # Get database session
            db = next(get_db())

            try:
                response_data = ResponseCreate(
                    survey_id=self.current_public_survey.id,
                    responses=self.survey_responses,
                    respondent_name=self.respondent_name if self.respondent_name else None,
                    respondent_email=self.respondent_email if self.respondent_email else None,
                )

                # Create response using service
                created_response = response_service.create_response(db, response_data)

                if created_response:
                    self.public_survey_completed = True
                    logger.info("Survey response submitted successfully")
                else:
                    logger.error("Failed to submit response")
                    
            finally:
                db.close()

        except Exception as e:
            logger.error(f"Error submitting response: {str(e)}")

def render_question(state: PublicSurveyState, question: SurveyQuestion) -> rx.Component:
    """Render a single question based on its type"""
    logger.info(f"Rendering question {question.id} of type {question.question_type}")
    
    return rx.cond(
        question.question_type == "text",
        rx.vstack(
            rx.text(question.question_text, font_weight="600", font_size="lg"),
            rx.cond(
                question.description,
                rx.text(question.description, color="gray.600", font_size="sm"),
                rx.fragment(),
            ),
            Input(
                placeholder="Enter your answer...",
                value=state.survey_responses.get(question.id, ""),
                on_change=lambda value: (logger.info(f"Text response changed for {question.id}: {value}"), state.set_response(question.id, value)),
                width="100%"
            ),
            spacing="3",
            width="100%"
        ),
        rx.cond(
            question.question_type == "number",
            rx.vstack(
                rx.text(question.question_text, font_weight="600", font_size="lg"),
                rx.cond(
                    question.description,
                    rx.text(question.description, color="gray.600", font_size="sm"),
                    rx.fragment(),
                ),
                Input(
                    type="number",
                    placeholder="Enter a number...",
                    value=state.survey_responses.get(question.id, ""),
                    on_change=lambda value: (logger.info(f"Number response changed for {question.id}: {value}"), state.set_response(question.id, value)),
                    width="100%"
                ),
                spacing="3",
                width="100%"
            ),
            rx.cond(
                question.question_type == "email",
                rx.vstack(
                    rx.text(question.question_text, font_weight="600", font_size="lg"),
                    rx.cond(
                        question.description,
                        rx.text(question.description, color="gray.600", font_size="sm"),
                        rx.fragment(),
                    ),
                    Input(
                        type="email",
                        placeholder="Enter your email...",
                        value=state.survey_responses.get(question.id, ""),
                        on_change=lambda value: (logger.info(f"Email response changed for {question.id}: {value}"), state.set_response(question.id, value)),
                        width="100%"
                    ),
                    spacing="3",
                    width="100%"
                ),
                rx.cond(
                    question.question_type == "radio",
                    rx.vstack(
                        rx.text(question.question_text, font_weight="600", font_size="lg"),
                        rx.cond(
                            question.description,
                            rx.text(question.description, color="gray.600", font_size="sm"),
                            rx.fragment()
                        ),
                        rx.vstack(
                            *[
                                rx.hstack(
                                    rx.radio(
                                        question.options[i],
                                        name=question.id,
                                        value=question.options[i],
                                        is_checked=state.survey_responses.get(question.id, "") == question.options[i],
                                        on_change=lambda value: (logger.info(f"Radio response changed for {question.id}: {value}"), state.set_response(question.id, value))
                                    ),
                                    rx.text(question.options[i]),
                                    spacing="2"
                                )
                                for i in range(len(question.options))
                            ],
                            spacing="2",
                            width="100%"
                        ),
                        spacing="3",
                        width="100%"
                    ),
                    rx.cond(
                        question.question_type == "checkbox",
                        rx.vstack(
                            rx.text(question.question_text, font_weight="600", font_size="lg"),
                            rx.cond(
                                question.description,
                                rx.text(question.description, color="gray.600", font_size="sm"),
                                rx.fragment()
                            ),
                            rx.vstack(
                                *[
                                    rx.hstack(
                                        rx.checkbox(
                                            is_checked=question.options[i] in state.survey_responses.get(question.id, []),
                                            on_change=lambda checked, option=question.options[i]: (
                                                logger.info(f"Checkbox response changed for {question.id}: {option} = {checked}"),
                                                state.toggle_checkbox_option(question.id, option)
                                            )
                                        ),
                                        rx.text(question.options[i]),
                                        spacing="2"
                                    )
                                    for i in range(len(question.options))
                                ],
                                spacing="2",
                                width="100%"
                            ),
                            spacing="3",
                            width="100%"
                        ),
                        rx.vstack(
                            rx.text(question.question_text, font_weight="600", font_size="lg"),
                            rx.text("Unsupported question type", color="red.500"),
                            spacing="3",
                            width="100%"
                        )
                    )
                )
            )
        )
    )


def survey_welcome_screen(state: PublicSurveyState) -> rx.Component:
    """Welcome screen for the survey"""
    logger.info("Rendering survey_welcome_screen")
    return rx.center(
        rx.vstack(
            rx.heading(
                rx.cond(
                    state.current_public_survey.welcome_title,
                    state.current_public_survey.welcome_title,
                    state.current_public_survey.title,
                ),
                size="8",
                text_align="center",
            ),
            rx.text(
                rx.cond(
                    state.current_public_survey.welcome_message,
                    state.current_public_survey.welcome_message,
                    state.current_public_survey.description,
                ),
                font_size="lg",
                text_align="center",
                color="gray.600",
                max_width="600px",
            ),
            rx.spacer(height="6"),
            rx.vstack(
                rx.text("Optional Information:", font_weight="600"),
                Input(
                    placeholder="Your name (optional)",
                    value=state.respondent_name,
                    on_change=lambda v: (logger.info(f"Name changed: {v}"), state.set_respondent_name(v)),
                    width="100%"
                ),
                Input(
                    placeholder="Your email (optional)",
                    value=state.respondent_email,
                    on_change=lambda v: (logger.info(f"Email changed: {v}"), state.set_respondent_email(v)),
                    width="100%"
                ),
                spacing="3",
                width="100%",
                max_width="400px",
            ),
            rx.spacer(height="6"),
            Button(
                "Start Survey",
                on_click=lambda _: (logger.info("Start Survey clicked"), state.next_question()),
                size="3",
                variant="solid",
                color_scheme="blue"
            ),
            spacing="6",
            align="center",
            max_width="800px",
            padding="8",
        ),
        height="100vh",
    )


def survey_question_screen(state: PublicSurveyState) -> rx.Component:
    """Question screen showing current question"""
    logger.info(f"Rendering survey_question_screen for question {state.public_question_index}")
    current_question = state.current_public_questions[state.public_question_index]

    return rx.center(
        rx.vstack(
            # Progress bar
            rx.vstack(
                rx.hstack(
                    rx.text(f"Question {state.public_question_index + 1} of {len(state.current_public_questions)}"),
                    rx.spacer(),
                    rx.text(f"{((state.public_question_index + 1) / len(state.current_public_questions) * 100):.0f}% Complete"),
                    width="100%",
                    justify="between",
                ),
                rx.progress(
                    value=(state.public_question_index + 1) / len(state.current_public_questions) * 100,
                    width="100%",
                    height="8px",
                    color_scheme="blue",
                ),
                spacing="2",
                width="100%",
            ),
            rx.spacer(height="8"),
            # Question content
            rx.box(
                render_question(state, current_question),
                bg="white",
                border_radius="lg",
                border="1px solid",
                border_color="gray.200",
                padding="8",
                width="100%",
                max_width="600px",
            ),
            rx.spacer(height="6"),
            # Navigation buttons
            rx.hstack(
                Button(
                    "Previous",
                    on_click=lambda _: (logger.info("Previous button clicked"), state.prev_question()),
                    variant="outline",
                    is_disabled=state.public_question_index == 0,
                ),
                rx.spacer(),
                rx.cond(
                    state.public_question_index == len(state.current_public_questions) - 1,
                    Button(
                        "Submit Survey",
                        on_click=lambda _: (logger.info("Submit Survey clicked"), state.submit_survey_response()),
                        variant="solid",
                        color_scheme="green"
                    ),
                    Button(
                        "Next",
                        on_click=lambda _: (logger.info("Next button clicked"), state.next_question()),
                        variant="solid",
                        color_scheme="blue"
                    )
                ),
                width="100%",
                max_width="600px",
            ),
            spacing="4",
            align="center",
            width="100%",
            max_width="800px",
            padding="8",
        ),
        height="100vh",
        bg="gray.50",
    )


def survey_complete_screen(state: PublicSurveyState) -> rx.Component:
    """Thank you screen after survey completion"""
    logger.info("Rendering survey_complete_screen")
    return rx.center(
        rx.vstack(
            rx.icon("check-circle", size=80, color="green.500"),
            rx.heading("Thank You!", size="8", text_align="center"),
            rx.text(
                rx.cond(
                    state.current_public_survey.thank_you_message,
                    state.current_public_survey.thank_you_message,
                    "Your response has been recorded successfully.",
                ),
                font_size="lg",
                text_align="center",
                color="gray.600",
                max_width="600px",
            ),
            rx.spacer(height="6"),
            Button(
                "Take Another Survey",
                on_click=lambda _: (logger.info("Take Another Survey clicked"), rx.redirect("/")),
                variant="solid",
                color_scheme="blue"
            ),
            spacing="6",
            align="center",
            max_width="800px",
            padding="8",
        ),
        height="100vh",
    )


def survey_not_found_screen() -> rx.Component:
    """Screen shown when survey is not found or not published"""
    logger.info("Rendering survey_not_found_screen")
    return rx.center(
        rx.vstack(
            rx.icon("alert-triangle", size=80, color="red.500"),
            rx.heading("Survey Not Found", size="8", text_align="center"),
            Alert(
                "The survey you're looking for doesn't exist or is no longer available.",
                variant="error"
            ),
            rx.spacer(height="6"),
            Button(
                "Go Home",
                on_click=lambda _: (logger.info("Go Home clicked"), rx.redirect("/")),
                variant="solid",
                color_scheme="blue"
            ),
            spacing="6",
            align="center",
            max_width="800px",
            padding="8",
        ),
        height="100vh",
    )


@rx.page(route="/survey/[public_survey_id]", on_load=PublicSurveyState.load_public_survey)
def public_survey() -> rx.Component:
    """Public survey taking page"""
    logger.info("Rendering public_survey page")
    return rx.container(
        rx.cond(
            PublicSurveyState.survey_not_found,
            survey_not_found_screen(),
            rx.cond(
                PublicSurveyState.public_survey_completed,
                survey_complete_screen(PublicSurveyState),
                rx.cond(
                    PublicSurveyState.public_question_index == -1,
                    survey_welcome_screen(PublicSurveyState),
                    survey_question_screen(PublicSurveyState),
                ),
            ),
        ),
        width="100%",
        max_width="none",
        padding="0",
    )


survey_public_page = public_survey
