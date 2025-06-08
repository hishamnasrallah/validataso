import reflex as rx
from typing import Dict, Any, List
from ..state import AppState
from ..models import Survey, Question

class PublicSurveyState(AppState):
    # Public survey state
    current_public_survey: Survey = Survey()
    current_public_questions: List[Question] = []
    survey_responses: Dict[str, Any] = {}
    current_question_index: int = -1
    public_survey_completed: bool = False
    survey_not_found: bool = False
    respondent_name: str = ""
    respondent_email: str = ""
    
    def load_public_survey(self, public_survey_id: str = ""):
        """Load public survey data from API"""
        self.log_debug("Loading public survey")
        # Handle case where public_survey_id might be passed from route or not at all
        if not public_survey_id:
            # Try to get public_survey_id from the router state if available
            try:
                from reflex.state import get_state
                router = get_state("RouterState")
                if router and hasattr(router, 'page') and hasattr(router.page, 'params'):
                    public_survey_id = router.page.params.get("public_survey_id", "")
            except:
                public_survey_id = ""
        
        if not public_survey_id:
            self.survey_not_found = True
            self.log_debug("No survey ID provided")
            return
        
        try:
            response = requests.get(f"{self.API_URL}/surveys/{public_survey_id}", timeout=10)
            
            if response.status_code == 200:
                survey_data = response.json()
                
                # Check if survey is published
                if not survey_data.get("is_published", False):
                    self.survey_not_found = True
                    self.log_debug(f"Survey {public_survey_id} is not published")
                    return
                
                # Load survey data
                self.current_public_survey = Survey(
                    id=survey_data.get("id", ""),
                    title=survey_data.get("title", ""),
                    description=survey_data.get("description", ""),
                    welcome_title=survey_data.get("welcome_title", ""),
                    welcome_message=survey_data.get("welcome_message", ""),
                    thank_you_message=survey_data.get("thank_you_message", ""),
                    topic=survey_data.get("topic", ""),
                    is_published=survey_data.get("is_published", False)
                )
                
                # Load questions
                questions_data = survey_data.get("questions", [])
                if isinstance(questions_data, str):
                    import json
                    questions_data = json.loads(questions_data)
                
                self.current_public_questions = [
                    Question(
                        id=q.get("id", ""),
                        question_text=q.get("question_text", ""),
                        question_type=q.get("question_type", "text"),
                        ordinal=q.get("ordinal", 1),
                        required=q.get("required", True),
                        options=q.get("options", []),
                        min_value=q.get("min_value"),
                        max_value=q.get("max_value")
                    )
                    for q in questions_data
                ]
                
                # Sort questions by ordinal
                self.current_public_questions.sort(key=lambda x: x.ordinal)
                
                # Reset state
                self.current_question_index = -1  # Start with welcome screen
                self.survey_responses = {}
                self.public_survey_completed = False
                self.survey_not_found = False
                
                self.log_debug(f"Loaded public survey: {public_survey_id}")
                
            else:
                self.survey_not_found = True
                self.log_debug(f"Survey {public_survey_id} not found: {response.status_code}")
                
        except Exception as e:
            self.survey_not_found = True
            self.log_debug(f"Error loading survey {public_survey_id}: {str(e)}")
    
    def set_response(self, question_id: str, value: Any):
        """Set response for a question"""
        self.survey_responses[question_id] = value
        self.log_debug(f"Set response for {question_id}: {value}")
    
    def next_question(self):
        """Move to next question"""
        if self.current_question_index < len(self.current_public_questions) - 1:
            self.current_question_index += 1
    
    def prev_question(self):
        """Move to previous question"""
        if self.current_question_index > 0:
            self.current_question_index -= 1
    
    def set_respondent_name(self, value: str):
        """Set respondent name"""
        self.respondent_name = value
    
    def set_respondent_email(self, value: str):
        """Set respondent email"""
        self.respondent_email = value
    
    def toggle_checkbox_option(self, question_id: str, option: str):
        """Toggle checkbox option in response"""
        current_responses = self.survey_responses.get(question_id, [])
        if option in current_responses:
            current_responses.remove(option)
        else:
            current_responses.append(option)
        self.survey_responses[question_id] = current_responses
        self.log_debug(f"Toggled checkbox {question_id}: {option}")
    
    def submit_survey_response(self):
        """Submit the completed survey response"""
        try:
            import requests
            
            response_data = {
                "survey_id": self.current_public_survey.id,
                "responses": self.survey_responses,
                "respondent_name": self.respondent_name if self.respondent_name else None,
                "respondent_email": self.respondent_email if self.respondent_email else None
            }
            
            response = requests.post(
                f"{self.API_URL}/surveys/{self.current_public_survey.id}/responses",
                json=response_data,
                timeout=10
            )
            
            if response.status_code == 200:
                self.public_survey_completed = True
                self.log_debug("Survey response submitted successfully")
            else:
                self.log_debug(f"Failed to submit response: {response.status_code}")
                
        except Exception as e:
            self.log_debug(f"Error submitting response: {str(e)}")

def render_question(state: PublicSurveyState, question: Question) -> rx.Component:
    """Render a single question based on its type"""
    
    return rx.cond(
        question.question_type == "text",
        rx.vstack(
            rx.text(question.question_text, font_weight="600", font_size="lg"),
            rx.cond(
                question.description,
                rx.text(question.description, color="gray.600", font_size="sm"),
                rx.fragment()
            ),
            rx.input(
                placeholder="Enter your answer...",
                value=state.survey_responses.get(question.id, ""),
                on_change=lambda value: state.set_response(question.id, value),
                width="100%"
            ),
            spacing="3",
            align="start",
            width="100%"
        ),
        rx.cond(
            question.question_type == "textarea",
            rx.vstack(
                rx.text(question.question_text, font_weight="600", font_size="lg"),
                rx.cond(
                    question.description,
                    rx.text(question.description, color="gray.600", font_size="sm"),
                    rx.fragment()
                ),
                rx.text_area(
                    placeholder="Enter your answer...",
                    value=state.survey_responses.get(question.id, ""),
                    on_change=lambda value: state.set_response(question.id, value),
                    width="100%",
                    height="120px"
                ),
                spacing="3",
                align="start",
                width="100%"
            ),
            rx.cond(
                question.question_type == "rating",
                rx.vstack(
                    rx.text(question.question_text, font_weight="600", font_size="lg"),
                    rx.cond(
                        question.description,
                        rx.text(question.description, color="gray.600", font_size="sm"),
                        rx.fragment()
                    ),
                    rx.text("Rating question - simplified for demo", color="blue.600"),
                    spacing="3",
                    align="start",
                    width="100%"
                ),
                rx.vstack(
                    rx.text(question.question_text, font_weight="600", font_size="lg"),
                    rx.text("Question rendering - type support coming soon", color="gray.600"),
                    spacing="3",
                    align="start",
                    width="100%"
                )
            )
        )
    )

def survey_welcome_screen(state: PublicSurveyState) -> rx.Component:
    """Welcome screen for the survey"""
    return rx.center(
        rx.vstack(
            rx.heading(
                rx.cond(
                    state.current_public_survey.welcome_title,
                    state.current_public_survey.welcome_title,
                    state.current_public_survey.title
                ),
                size="8",
                text_align="center"
            ),
            rx.text(
                rx.cond(
                    state.current_public_survey.welcome_message,
                    state.current_public_survey.welcome_message,
                    state.current_public_survey.description
                ),
                font_size="lg",
                text_align="center",
                color="gray.600",
                max_width="600px"
            ),
            rx.spacer(height="6"),
            rx.vstack(
                rx.text("Optional Information:", font_weight="600"),
                rx.input(
                    placeholder="Your name (optional)",
                    value=state.respondent_name,
                    on_change=state.set_respondent_name,
                    width="100%"
                ),
                rx.input(
                    placeholder="Your email (optional)",
                    value=state.respondent_email,
                    on_change=state.set_respondent_email,
                    width="100%"
                ),
                spacing="3",
                width="100%",
                max_width="400px"
            ),
            rx.spacer(height="6"),
            rx.button(
                "Start Survey",
                on_click=state.next_question,
                size="3",
                color_scheme="blue"
            ),
            spacing="6",
            align="center",
            max_width="800px",
            padding="8"
        ),
        height="100vh"
    )

def survey_question_screen(state: PublicSurveyState) -> rx.Component:
    """Question screen showing current question"""
    current_question = state.current_public_questions[state.current_question_index]
    
    return rx.center(
        rx.vstack(
            # Progress bar
            rx.vstack(
                rx.hstack(
                    rx.text(f"Question {state.current_question_index + 1} of {state.current_public_questions.length()}"),
                    rx.spacer(),
                    rx.text(f"{((state.current_question_index + 1) / state.current_public_questions.length() * 100):.0f}% Complete"),
                    width="100%",
                    justify="between"
                ),
                rx.progress(
                    value=(state.current_question_index + 1) / state.current_public_questions.length() * 100,
                    width="100%",
                    height="8px",
                    color_scheme="blue"
                ),
                spacing="2",
                width="100%"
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
                max_width="600px"
            ),
            
            rx.spacer(height="6"),
            
            # Navigation buttons
            rx.hstack(
                rx.button(
                    "Previous",
                    on_click=state.prev_question,
                    variant="outline",
                    is_disabled=state.current_question_index == 0
                ),
                rx.spacer(),
                rx.cond(
                    state.current_question_index == state.current_public_questions.length() - 1,
                    rx.button(
                        "Submit Survey",
                        on_click=state.submit_survey_response,
                        color_scheme="green"
                    ),
                    rx.button(
                        "Next",
                        on_click=state.next_question,
                        color_scheme="blue"
                    )
                ),
                width="100%",
                max_width="600px"
            ),
            
            spacing="4",
            align="center",
            width="100%",
            max_width="800px",
            padding="8"
        ),
        height="100vh",
        bg="gray.50"
    )

def survey_complete_screen(state: PublicSurveyState) -> rx.Component:
    """Thank you screen after survey completion"""
    return rx.center(
        rx.vstack(
            rx.icon("check-circle", size=80, color="green.500"),
            rx.heading("Thank You!", size="8", text_align="center"),
            rx.text(
                rx.cond(
                    state.current_public_survey.thank_you_message,
                    state.current_public_survey.thank_you_message,
                    "Your response has been recorded successfully."
                ),
                font_size="lg",
                text_align="center",
                color="gray.600",
                max_width="600px"
            ),
            rx.spacer(height="6"),
            rx.button(
                "Take Another Survey",
                on_click=rx.redirect("/"),
                color_scheme="blue"
            ),
            spacing="6",
            align="center",
            max_width="800px",
            padding="8"
        ),
        height="100vh"
    )

def survey_not_found_screen() -> rx.Component:
    """Screen shown when survey is not found or not published"""
    return rx.center(
        rx.vstack(
            rx.icon("alert-triangle", size=80, color="red.500"),
            rx.heading("Survey Not Found", size="8", text_align="center"),
            rx.text(
                "The survey you're looking for doesn't exist or is no longer available.",
                font_size="lg",
                text_align="center",
                color="gray.600",
                max_width="600px"
            ),
            rx.spacer(height="6"),
            rx.button(
                "Go Home",
                on_click=rx.redirect("/"),
                color_scheme="blue"
            ),
            spacing="6",
            align="center",
            max_width="800px",
            padding="8"
        ),
        height="100vh"
    )

@rx.page(route="/survey/[public_survey_id]", on_load=PublicSurveyState.load_public_survey)
def public_survey() -> rx.Component:
    """Public survey taking page"""
    return rx.container(
        rx.cond(
            PublicSurveyState.survey_not_found,
            survey_not_found_screen(),
            rx.cond(
                PublicSurveyState.public_survey_completed,
                survey_complete_screen(PublicSurveyState),
                rx.cond(
                    PublicSurveyState.current_question_index == -1,
                    survey_welcome_screen(PublicSurveyState),
                    survey_question_screen(PublicSurveyState)
                )
            )
        ),
        width="100%",
        max_width="none",
        padding="0"
    ) 