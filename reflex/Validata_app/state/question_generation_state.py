"""QuestionGenerationState class for AppState."""

import datetime
import json
import logging
import os
import re
import sys
import uuid
from typing import ClassVar, Any, Dict, List, Optional, Union

import reflex as rx
import requests
from reflex.event import EventSpec

from Validata_app.db.session import get_db
from Validata_app.models import Survey, SurveyQuestion
from Validata_app.services import survey_service
from Validata_app.state.app_state import AppState

logger = logging.getLogger(__name__)


class QuestionGenerationState(AppState):
    """Provides chat state for the app."""

    current_survey: Survey = Survey()
    survey_topic: str = ""
    survey_questions: list[SurveyQuestion] = [SurveyQuestion()]  # Start with dummy question for proper typing
    current_question_index: int = 0
    question_approvals: ClassVar[dict[str, bool]] = {}
    current_question_batch_id: str = ""
    survey_meta_prompt_id: str = ""
    generation_retry_count: int = 0
    max_generation_retries: int = 5
    generation_strategies: ClassVar[list[str]] = [
        "structured_json",
        "conversational",
        "step_by_step",
        "example_based",
        "simple_prompt",
    ]
    current_generation_strategy: str = ""
    generation_status: str = "idle"  # idle, creating_meta, generating, retrying, failed, completed
    pending_questions_batch: list[Dict[str, Any]] = []
    approved_questions_count: int = 0
    rejected_questions_count: int = 0

    def _set_survey_metadata(self, topic: str) -> None:
        """Set survey metadata based on topic."""
        self.current_survey.topic = topic
        self.current_survey.title = f"{topic.title()} Survey"
        self.current_survey.description = f"Share your thoughts and experiences about {topic}"
        self.current_survey.welcome_title = f"Welcome to our {topic.title()} Survey!"
        self.current_survey.welcome_message = f"""
Thank you for taking the time to participate in our {topic} survey.
Your feedback is valuable to us and will help us improve our services.

This survey should take approximately 5-10 minutes to complete.
All responses are confidential and will be used for research purposes only.

Please answer all questions honestly and to the best of your ability.
        """.strip()
        self.current_survey.thank_you_message = f"""
Thank you for completing our {topic} survey!

Your feedback is incredibly valuable and will help us make improvements.
If you have any additional comments or questions, please don't hesitate to contact us.

We appreciate your time and participation.
        """.strip()

    def _create_question_generation_prompt(self, topic: str) -> str:
        """Create a structured prompt for AI to generate survey questions."""
        return f"""
You need to generate survey questions about "{topic}" and return them as a JSON array.

Feel free to think through your approach if it helps you create better questions.
Your response should include a valid JSON array of survey questions.

The JSON format should be:
[
  {{
    "question_text": "How satisfied are you with {topic}?",
    "question_type": "rating",
    "description": "Rate from 1 to 5",
    "required": true,
    "options": [],
    "min_value": 1,
    "max_value": 5
  }},
  {{
    "question_text": "What do you like most about {topic}?",
    "question_type": "text",
    "description": "Please share your thoughts",
    "required": false,
    "options": [],
    "min_value": null,
    "max_value": null
  }}
]

Requirements for each question:
- question_text: Clear, engaging question (string)
- question_type: "multiple_choice", "text", "rating", "yes_no", "email", or "number"
- description: Help text (string, can be empty "")
- required: true or false
- options: Array for multiple_choice, empty array [] for others
- min_value/max_value: Numbers for rating/number types, null for others

Generate 8-12 diverse and thoughtful questions about: {topic}

Make sure your response includes a valid JSON array that I can parse."""

    def generate_questions(self, topic: str) -> list[SurveyQuestion]:
        """Generate a list of questions for a given topic."""
        if not topic:
            raise Exception("Topic is required to generate questions")

        # Initialize current_survey if None
        if self.current_survey is None:
            self.current_survey = Survey()

        self.current_survey.topic = topic
        if os.getenv("TESTING", "false").lower() == "true":
            return [
                SurveyQuestion(
                    id="q_1",
                    question_text=f"How satisfied are you with {topic}?",
                    question_type="rating",
                    ordinal=1,
                    min_value=1,
                    max_value=5,
                    conditions=[],
                ),
                SurveyQuestion(
                    id="q_2",
                    question_text=f"Which aspects of {topic} do you use most?",
                    question_type="multiple_choice",
                    ordinal=2,
                    options=["Option A", "Option B", "Option C"],
                    conditions=[],
                ),
                SurveyQuestion(
                    id="q_3",
                    question_text=f"Any additional feedback about {topic}?",
                    question_type="text",
                    ordinal=3,
                    conditions=[],
                ),
            ]

        try:
            self.log_info(f"Generating questions for topic: {topic}")

            # Try AI generation with short timeout
            try:
                prompt = self._create_question_generation_prompt(topic)
                ai_response = self.call_ai_service(prompt)

                # Try to parse AI response
                questions = self._parse_ai_questions_response(ai_response, topic)

                if questions and len(questions) > 0:
                    self.log_info(f"AI generated {len(questions)} questions for topic: {topic}")
                    return questions
                else:
                    raise Exception("No valid questions parsed from AI response")

            except Exception as ai_error:
                self.log_warning(f"AI generation failed for '{topic}': {ai_error!s}")
                # Immediately fall back to reliable questions

            # Always use fallback questions - they work for ANY topic
            fallback_questions = self._create_fallback_questions(topic)
            self.log_info(f"Using {len(fallback_questions)} fallback questions for '{topic}'")
            return fallback_questions

        except Exception as e:
            self.log_error(f"Question generation completely failed: {e!s}")
            # Final fallback - ensure we always return something
            return self._create_fallback_questions(topic or "survey")

    def _clean_ai_response_for_json(self, response: str) -> str:
        """Clean AI response to extract JSON by removing thinking tags and non-JSON content."""
        if not response:
            return ""

        response = response.strip()

        # Remove thinking tags and their content
        response = re.sub(r"<think>.*?</think>", "", response, flags=re.DOTALL | re.IGNORECASE)

        # Remove any HTML-like tags
        response = re.sub(r"<[^>]+>", "", response)

        # Look for JSON array patterns more aggressively
        # Find the first '[' and last ']' that could contain valid JSON
        json_start = -1
        json_end = -1
        bracket_count = 0
        in_string = False
        escape_next = False

        for i, char in enumerate(response):
            if escape_next:
                escape_next = False
                continue

            if char == "\\":
                escape_next = True
                continue

            if char == '"' and not escape_next:
                in_string = not in_string
                continue

            if not in_string:
                if char == "[":
                    if json_start == -1:
                        json_start = i
                    bracket_count += 1
                elif char == "]":
                    bracket_count -= 1
                    if bracket_count == 0 and json_start != -1:
                        json_end = i
                        break

        if json_start != -1 and json_end != -1:
            potential_json = response[json_start : json_end + 1].strip()

            # Validate it's actually JSON
            try:
                json.loads(potential_json)
                return potential_json
            except json.JSONDecodeError:
                pass

        # If no valid JSON array found, try simpler extraction
        # Look for content between first [ and last ]
        start_idx = response.find("[")
        end_idx = response.rfind("]")

        if start_idx != -1 and end_idx != -1 and start_idx < end_idx:
            return response[start_idx : end_idx + 1].strip()

        # Last resort: return cleaned response
        return response.strip()

    def _parse_ai_questions_response(self, ai_response: str, topic: str) -> list[SurveyQuestion]:
        """Parse AI response into Question objects."""
        try:
            # Validate input
            if not ai_response:
                logger.error("AI response is empty or None")
                raise Exception("No questions found in AI response")

            # Clean the response to extract JSON
            response_text = ai_response.strip()
            msg = f"Processing AI response (length: {len(response_text)}): {response_text[:200]}..."
            logger.debug(msg)

            # First try JSON parsing
            clean_json = self._clean_ai_response_for_json(response_text)
            if clean_json:
                try:
                    questions_data = json.loads(clean_json)
                    logger.debug("Successfully parsed cleaned JSON")

                    if isinstance(questions_data, list):
                        questions = []
                        for i, q_data in enumerate(questions_data, 1):
                            # Validate required fields
                            if not isinstance(q_data, dict):
                                continue

                            question_text = q_data.get("question_text", "").strip()
                            question_type = q_data.get("question_type", "text").strip().lower()

                            if not question_text:
                                continue

                            # Validate question type
                            valid_types = [
                                "multiple_choice",
                                "text",
                                "rating",
                                "yes_no",
                                "email",
                                "number",
                            ]
                            if question_type not in valid_types:
                                question_type = "text"

                            question = SurveyQuestion(
                                id=f"q_{i}",
                                question_text=question_text,
                                question_type=question_type,
                                ordinal=i,
                                required=q_data.get("required", True),
                                description=q_data.get("description", "").strip(),
                                options=q_data.get("options", [])
                                if question_type == "multiple_choice"
                                else [],
                                min_value=q_data.get("min_value")
                                if question_type in ["rating", "number"]
                                else None,
                                max_value=q_data.get("max_value")
                                if question_type in ["rating", "number"]
                                else None,
                                conditions=[],  # Explicitly set conditions to empty list
                            )

                            questions.append(question)

                        if questions:
                            msg = f"Successfully parsed {len(questions)} questions from JSON"
                            logger.info(msg)
                            return questions
                except json.JSONDecodeError as e:
                    msg = f"JSON parsing failed: {e!s}, trying natural language parsing"
                    logger.debug(msg)

            # If JSON parsing failed, try natural language parsing
            logger.debug("Attempting natural language question parsing")
            questions = self._parse_natural_language_questions(response_text, topic)
            if questions:
                msg = f"Successfully parsed {len(questions)} questions from natural language"
                logger.info(msg)
                return questions

            # If no questions found, raise exception
            raise Exception("No valid questions found in AI response")

        except Exception as e:
            msg = f"Failed to parse AI questions: {e!s}"
            logger.exception(msg)
            raise e

    def _parse_natural_language_questions(self, response: str, topic: str) -> list[SurveyQuestion]:
        """Parse natural language quiz format into Question objects."""
        try:
            questions = []

            # Split response into lines for processing
            lines = response.split("\n")
            current_question = None
            current_options = []
            question_counter = 0

            for line in lines:
                line = line.strip()
                if not line:
                    continue

                # Check if this is a numbered question
                question_match = re.match(r"^\s*(\d+)\.?\s+(.+)$", line)
                if question_match:
                    # Save previous question if exists
                    if current_question:
                        question_counter += 1
                        question_type = "multiple_choice" if current_options else "text"
                        question = SurveyQuestion(
                            id=f"q_{question_counter}",
                            question_text=current_question,
                            question_type=question_type,
                            ordinal=question_counter,
                            required=True,
                            description="",
                            options=current_options if question_type == "multiple_choice" else [],
                            conditions=[],
                        )
                        questions.append(question)

                    # Start new question
                    current_question = question_match.group(2).strip()
                    current_options = []
                    continue

                # Check if this is a multiple choice option
                option_match = re.match(r"^\s*([A-Z])\)\s+(.+)$", line)
                if option_match and current_question:
                    option_text = option_match.group(2).strip()
                    current_options.append(option_text)
                    continue

                # Check if this is a True/False question
                if current_question and re.search(r"True\s+or\s+False", line, re.IGNORECASE):
                    current_options = ["True", "False"]
                    continue

                # If we have a current question and this line looks like a question,
                # save the current one and start a new one
                if current_question and any(
                    word in line.lower()
                    for word in [
                        "what",
                        "how",
                        "which",
                        "why",
                        "when",
                        "where",
                        "is",
                        "are",
                        "do",
                        "does",
                    ]
                ):
                    # Save current question
                    question_counter += 1
                    question_type = "multiple_choice" if current_options else "text"
                    question = SurveyQuestion(
                        id=f"q_{question_counter}",
                        question_text=current_question,
                        question_type=question_type,
                        ordinal=question_counter,
                        required=True,
                        description="",
                        options=current_options if question_type == "multiple_choice" else [],
                        conditions=[],
                    )
                    questions.append(question)

                    # Start new question
                    current_question = line
                    current_options = []

            # Don't forget the last question
            if current_question:
                question_counter += 1
                question_type = "multiple_choice" if current_options else "text"
                question = SurveyQuestion(
                    id=f"q_{question_counter}",
                    question_text=current_question,
                    question_type=question_type,
                    ordinal=question_counter,
                    required=True,
                    description="",
                    options=current_options if question_type == "multiple_choice" else [],
                    conditions=[],
                )
                questions.append(question)

            msg = f"Parsed {len(questions)} questions from natural language"
            logger.debug(msg)
            return questions

        except Exception as e:
            msg = f"Error parsing natural language questions: {e!s}"
            logger.exception(msg)
            return []

    def _create_fallback_questions(self, topic: str) -> list[SurveyQuestion]:
        """Create basic fallback questions if AI generation fails."""
        logger.warning("Using fallback question generation")

        return [
            SurveyQuestion(
                id="q_1",
                question_text=f"How would you rate your overall experience with {topic}?",
                question_type="rating",
                ordinal=1,
                description="Rate from 1 (very poor) to 5 (excellent)",
                min_value=1,
                max_value=5,
                required=True,
                conditions=[],
            ),
            SurveyQuestion(
                id="q_2",
                question_text=f"What do you like most about {topic}?",
                question_type="text",
                ordinal=2,
                description="Please share your thoughts",
                required=False,
                conditions=[],
            ),
            SurveyQuestion(
                id="q_3",
                question_text=f"Would you recommend {topic} to others?",
                question_type="yes_no",
                ordinal=3,
                required=True,
                conditions=[],
            ),
        ]

    def get_approval_status(self, question_id: str) -> str:
        """Get approval status for a question."""
        try:
            if self.question_approvals is None:
                return "pending"

            approval = self.question_approvals.get(question_id)
            if approval is True:
                return "approved"
            elif approval is False:
                return "rejected"
            else:
                return "pending"
        except Exception as e:
            self.log_error(f"Failed to get approval status: {e!s}")
            return "pending"

    def ensure_questions_have_conditions(self) -> None:
        """Ensure all questions in state have conditions field initialized."""
        try:
            # Check survey_questions
            if self.survey_questions:
                for question in self.survey_questions:
                    if not hasattr(question, "conditions") or question.conditions is None:
                        question.conditions = []
                        self.log_debug(f"Initialized conditions for question: {question.id}")

            # Check questions in saved surveys
            if self.saved_surveys:
                for survey in self.saved_surveys:
                    if hasattr(survey, "questions") and survey.questions:
                        for question in survey.questions:
                            if not hasattr(question, "conditions") or question.conditions is None:
                                question.conditions = []
                                self.log_debug(
                                    f"Initialized conditions for saved survey question: {question.id}"
                                )
        except Exception as e:
            self.log_error(f"Error ensuring questions have conditions: {e!s}")

    @rx.event
    def add_question(
        self,
        question_text: str = "New question...",
        question_type: str = "multiple_choice",
    ):
        """Add a new question to the survey."""
        if self.survey_questions is None:
            self.survey_questions = []

        new_question = SurveyQuestion(
            id=str(uuid.uuid4()),
            question_text=question_text,
            question_type=question_type,
            ordinal=len(self.survey_questions) + 1,
            conditions=[],  # Explicitly set conditions to empty list
            options=[],  # Explicitly set options to empty list
            description="",  # Explicitly set description
            required=False,  # Explicitly set required
        )
        self.survey_questions.append(new_question)
        msg = f"Added new question: {question_text}"
        logger.info(msg)

    @rx.event
    def add_question_click_handler(self, _):
        """Wrapper for add_question that accepts event data but doesn't use it - for Button on_click handlers."""
        self.add_question()

    @rx.event
    def update_question(self, index: int, text: str, qtype: str) -> None:
        """Update question at index."""
        # Initialize survey_questions if None
        if self.survey_questions is None:
            self.survey_questions = []

        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].question_text = text
            self.survey_questions[index].question_type = qtype
            msg = f"Updated question {index + 1}"
            logger.info(msg)

    @rx.event
    def update_question_text(self, index: int, text: str) -> None:
        """Update question text at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].question_text = text
            msg = f"Updated question {index + 1} text"
            logger.info(msg)

    @rx.event
    def update_question_type(self, index: int, qtype: str) -> None:
        """Update question type at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].question_type = qtype
            msg = f"Updated question {index + 1} type to {qtype}"
            logger.info(msg)

    @rx.event
    def update_question_description(self, index: int, description: str) -> None:
        """Update question description at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].description = description
            msg = f"Updated question {index + 1} description"
            logger.info(msg)

    @rx.event
    def update_question_required(self, index: int, required: bool) -> None:
        """Update question required status at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].required = required
            msg = f"Updated question {index + 1} required status to {required}"
            logger.info(msg)

    @rx.event
    def update_question_min_value(self, index: int, min_val: int) -> None:
        """Update question min value for rating/number questions."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].min_value = min_val

    @rx.event
    def update_question_max_value(self, index: int, max_val: int) -> None:
        """Update question max value for rating/number questions."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].max_value = max_val

    @rx.event
    def handle_number_input(self, index: int, value_str: str, field: str) -> None:
        """Handle number input safely to avoid Var errors."""
        try:
            if value_str and value_str.strip():
                value = int(value_str.strip())
                if field == "min_value":
                    self.update_question_min_value(index, value)
                elif field == "max_value":
                    self.update_question_max_value(index, value)
        except (ValueError, AttributeError):
            pass  # Ignore invalid input

    @rx.event
    def add_question_option(self, question_index: int, option_text: str) -> None:
        """Add option to multiple choice question."""
        if 0 <= question_index < len(self.survey_questions):
            self.survey_questions[question_index].options.append(option_text)
            msg = f"Added option '{option_text}' to question {question_index + 1}"
            logger.info(msg)

    @rx.event
    def delete_question(self, index: int) -> None:
        """Delete question from survey and reorder ordinals."""
        # Initialize survey_questions if None
        if self.survey_questions is None:
            self.survey_questions = []

        if 0 <= index < len(self.survey_questions):
            del self.survey_questions[index]
            for i, q in enumerate(self.survey_questions):
                q.ordinal = i + 1
            self.log_info(f"Deleted question at index {index}")

    @rx.event
    def reset_survey(self) -> None:
        """Reset the current survey state."""
        self.current_survey = Survey()
        self.current_survey_id = ""
        self.survey_topic = ""
        self.survey_questions = []
        self.current_question_index = 0
        self.log_info("Survey state reset")

    # Question routing condition management methods
    @rx.event
    def add_routing_condition(self, question_index: int) -> None:
        """Add a new routing condition to a question."""
        try:
            if 0 <= question_index < len(self.survey_questions):
                question = self.survey_questions[question_index]
                # Ensure conditions is initialized as a list
                if question.conditions is None:
                    question.conditions = []

                new_condition = {
                    "answer_value": "",
                    "action": "end_survey",
                    "end_message": "Thank you for completing the survey.",
                    "target_question_id": None,
                }
                question.conditions.append(new_condition)
                self.log_debug(f"Added new routing condition to question {question_index}")
        except Exception as e:
            self.log_error(f"Error adding routing condition: {str(e)}")

    @rx.event
    def delete_routing_condition(self, question_index: int, condition_index: int) -> None:
        """Delete a routing condition from a question."""
        try:
            if 0 <= question_index < len(self.survey_questions):
                question = self.survey_questions[question_index]
                # Ensure conditions is initialized as a list
                if question.conditions is None:
                    question.conditions = []

                if 0 <= condition_index < len(question.conditions):
                    del question.conditions[condition_index]
                    msg = f"Removed routing condition {condition_index} "
                    msg += f"from question {question_index}"
                    self.log_debug(msg)
        except Exception as e:
            self.log_error(f"Error removing routing condition: {e!s}")

    @rx.event
    def save_current_survey(self):
        """Save the current survey to database using direct calls by default, HTTP requests only when explicitly requested."""
        try:
            if not self.current_survey.title:
                self.current_survey.title = f"Survey {len(self.saved_surveys) + 1}"

            if not self.current_survey.id:
                self.current_survey.id = str(uuid.uuid4())
                self.current_survey.created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

            questions_json = [q.model_dump() for q in self.current_survey.questions]

            survey_data = {
                "id": self.current_survey.id,
                "title": self.current_survey.title,
                "description": self.current_survey.description,
                "questions": questions_json,
                "created_at": self.current_survey.created_at,
            }

            testing_mode = (
                os.getenv("TESTING", "false").lower() == "true" or "pytest" in sys.modules
            )

            if testing_mode:
                self.log_debug("Saving survey via HTTP requests (testing mode)")
                try:
                    if any(s.id == self.current_survey.id for s in self.saved_surveys):
                        # Update existing survey
                        response = requests.put(
                            f"{self.API_URL}/surveys/{self.current_survey.id}",
                            json=survey_data,
                            headers=self.get_auth_headers(),
                            timeout=10,
                        )
                    else:
                        # Create new survey
                        response = requests.post(
                            f"{self.API_URL}/surveys",
                            json=survey_data,
                            headers=self.get_auth_headers(),
                            timeout=10,
                        )

                    response.raise_for_status()

                    # Update local state
                    if not any(s.id == self.current_survey.id for s in self.saved_surveys):
                        self.saved_surveys.append(self.current_survey)

                    self.log_debug(f"Survey {self.current_survey.id} saved via HTTP")

                except Exception as e:
                    self.log_error(f"Error saving survey via HTTP: {str(e)}")
            else:
                # Use direct database calls
                db = next(get_db())

                try:
                    user = self.get_user_from_token()
                    if user and user.id:
                        survey_service.save_survey(db, user.id, survey_data)

                        # Update local state
                        if not any(s.id == self.current_survey.id for s in self.saved_surveys):
                            self.saved_surveys.append(self.current_survey)
                        else:  # update existing
                            for i, s in enumerate(self.saved_surveys):
                                if s.id == self.current_survey.id:
                                    self.saved_surveys[i] = self.current_survey
                                    break

                        self.log_debug(f"Survey {self.current_survey.id} saved via direct call")
                finally:
                    db.close()
        except Exception as e:
            self.log_error(f"Error saving survey: {e!s}")

    @rx.event
    def approve_question(self, question_id: str) -> EventSpec:
        """Approve a specific question."""
        try:
            # Initialize question_approvals if None
            if self.question_approvals is None:
                self.question_approvals = {}

            self.question_approvals[question_id] = True
            self.log_info(f"Question approved: {question_id}")
            self.set_status_message("Question approved!")

        except Exception as e:
            error_msg = f"Failed to approve question: {str(e)}"
            self.set_status_message(error_msg)
            self.log_error(error_msg)

    @rx.event
    def reject_question(self, question_id: str) -> EventSpec:
        """Reject a specific question."""
        try:
            # Initialize question_approvals if None
            if self.question_approvals is None:
                self.question_approvals = {}

            # Mark as rejected
            self.question_approvals[question_id] = False
            self.rejected_questions_count += 1

            self.log_info(f"Question rejected: {question_id}")
            self.status_message = "❌ Question rejected!"
            self._trigger_ui_refresh()

        except Exception as e:
            error_msg = f"Failed to reject question: {e!s}"
            self.status_message = error_msg
            self.log_error(error_msg)

    @rx.event
    def approve_all_questions(self) -> EventSpec:
        """Approve all pending questions and add them to the survey."""
        try:
            if not self.pending_questions_batch:
                self.log_warning("No pending questions to approve")
                self.status_message = "No pending questions to approve"
                return

            approved_count = 0
            # Process each pending question
            for question_data in self.pending_questions_batch[
                :
            ]:  # Copy list to avoid modification during iteration
                try:
                    # Convert to Question object and add to survey
                    from Validata_app.models.question import Question

                    new_question = Question(
                        id=question_data.get("id", ""),
                        question_text=question_data.get("question_text", ""),
                        question_type=question_data.get("question_type", "text"),
                        required=question_data.get("required", False),
                        description=question_data.get("description", ""),
                        options=question_data.get("options", []),
                        min_value=question_data.get("min_value"),
                        max_value=question_data.get("max_value"),
                        ordinal=len(self.survey_questions) + 1,
                    )

                    # Add to survey questions
                    self.survey_questions.append(new_question)

                    # Track approval
                    self.question_approvals[question_data.get("id", "")] = True
                    approved_count += 1

                except Exception as e:
                    self.log_error(
                        f"Error approving question {question_data.get('question_text', '')}: {e!s}"
                    )

            # Clear pending questions after approval
            self.pending_questions_batch = []
            self.approved_questions_count += approved_count

            self.log_info(f"Approved {approved_count} questions")
            self.status_message = f"✅ Approved {approved_count} questions!"
            self._trigger_ui_refresh()

        except Exception as e:
            error_msg = f"Failed to approve all questions: {e!s}"
            self.status_message = error_msg
            self.log_error(error_msg)

    @rx.event
    def reject_all_questions(self) -> EventSpec:
        """Reject all pending questions."""
        try:
            if not self.pending_questions_batch:
                self.log_warning("No pending questions to reject")
                self.status_message = "No pending questions to reject"
                return

            rejected_count = len(self.pending_questions_batch)

            # Mark all as rejected
            for question_data in self.pending_questions_batch:
                question_id = question_data.get("id", "")
                if question_id:
                    self.question_approvals[question_id] = False

            # Clear pending questions
            self.pending_questions_batch = []
            self.rejected_questions_count += rejected_count

            self.log_info(f"Rejected {rejected_count} questions")
            self.status_message = f"❌ Rejected {rejected_count} questions"
            self._trigger_ui_refresh()

        except Exception as e:
            error_msg = f"Failed to reject all questions: {e!s}"
            self.status_message = error_msg
            self.log_error(error_msg)

    @rx.event
    def remove_rejected_questions(self) -> EventSpec:
        """Remove all rejected questions from pending batch."""
        try:
            if not self.pending_questions_batch:
                self.log_warning("No pending questions to remove")
                self.status_message = "No pending questions to remove"
                return

            initial_count = len(self.pending_questions_batch)

            # Filter out rejected questions
            self.pending_questions_batch = [
                question
                for question in self.pending_questions_batch
                if self.question_approvals.get(question.get("id", ""), None) != False
            ]

            removed_count = initial_count - len(self.pending_questions_batch)

            self.log_info(f"Removed {removed_count} rejected questions")
            self.status_message = f"🗑️ Removed {removed_count} rejected questions"
            self._trigger_ui_refresh()

        except Exception as e:
            error_msg = f"Failed to remove rejected questions: {e!s}"
            self.status_message = error_msg
            self.log_error(error_msg)
