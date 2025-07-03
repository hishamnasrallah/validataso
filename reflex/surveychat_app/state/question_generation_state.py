"""QuestionGenerationState class for AppState."""

import json
import logging
import os
import re
import uuid
from typing import ClassVar

import reflex as rx
from reflex.event import EventSpec

from surveychat_app.models import Survey, SurveyQuestion

logger = logging.getLogger(__name__)


class QuestionGenerationState:
    """Provides chat state for the app."""

    current_survey: Survey = Survey()

    survey_topic: str = ""
    survey_questions: ClassVar[list[SurveyQuestion]] = []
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
    pending_questions_batch: ClassVar[list[dict]] = []
    approved_questions_count: int = 0
    rejected_questions_count: int = 0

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
        """Parse AI response into Question objects"""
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

    def _set_survey_metadata(self, topic: str):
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

    @rx.event
    def add_question(
        self,
        question_text: str = "New question...",
        question_type: str = "multiple_choice",
    ) -> EventSpec:
        """Add a new question to the survey."""
        # Initialize survey_questions if None
        if self.survey_questions is None:
            self.survey_questions = []

        # Ensure all existing questions have conditions initialized
        self._ensure_questions_have_conditions()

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

        # Trigger UI refresh to ensure proper serialization
        self._trigger_ui_refresh()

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

    def update_question_text(self, index: int, text: str) -> None:
        """Update question text at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].question_text = text
            msg = f"Updated question {index + 1} text"
            logger.info(msg)

    def update_question_type(self, index: int, qtype: str) -> None:
        """Update question type at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].question_type = qtype
            msg = f"Updated question {index + 1} type to {qtype}"
            logger.info(msg)

    def update_question_description(self, index: int, description: str) -> None:
        """Update question description at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].description = description
            msg = f"Updated question {index + 1} description"
            logger.info(msg)

    def update_question_required(self, index: int, required: bool) -> None:
        """Update question required status at index."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].required = required
            msg = f"Updated question {index + 1} required status to {required}"
            logger.info(msg)

    def update_question_min_value(self, index: int, min_val: int) -> None:
        """Update question min value for rating/number questions."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].min_value = min_val

    def update_question_max_value(self, index: int, max_val: int) -> None:
        """Update question max value for rating/number questions."""
        if 0 <= index < len(self.survey_questions):
            self.survey_questions[index].max_value = max_val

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

    def add_question_option(self, question_index: int, option_text: str) -> None:
        """Add option to multiple choice question."""
        if 0 <= question_index < len(self.survey_questions):
            self.survey_questions[question_index].options.append(option_text)
            msg = f"Added option '{option_text}' to question {question_index + 1}"
            logger.info(msg)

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

    def reset_survey(self) -> None:
        """Reset the current survey state."""
        self.current_survey = Survey()
        self.current_survey_id = ""
        self.survey_topic = ""
        self.survey_questions = []
        self.current_question_index = 0
        self.log_info("Survey state reset")

    # Question routing condition management methods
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
