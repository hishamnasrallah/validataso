import logging
import os
import sys

import pytest

# Add the reflex directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "reflex"))

from surveychat_app.state import AppState
from surveychat_app.models import SurveyQuestion

logger = logging.getLogger(__name__)


@pytest.fixture
def app_state() -> AppState:
    """Create a fresh AppState instance for each test."""
    state = AppState()
    state.reset_all_state()
    return state


@pytest.fixture
def sample_conditional_questions():
    """Create sample questions with conditional logic for testing."""
    return [
        SurveyQuestion(
            id="q1",
            question_text="Are you satisfied with our service?",
            question_type="multiple_choice",
            ordinal=1,
            required=True,
            options=["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very Dissatisfied"],
            # New conditional logic fields
            conditions=[
                {
                    "answer_value": "Very Dissatisfied",
                    "action": "end_survey",
                    "target_question_id": None,
                    "end_message": "We're sorry to hear about your experience. Thank you for your feedback.",
                },
                {
                    "answer_value": "Dissatisfied",
                    "action": "skip_to_question",
                    "target_question_id": "q3",
                    "end_message": None,
                },
            ],
        ),
        SurveyQuestion(
            id="q2",
            question_text="What did you like most about our service?",
            question_type="text",
            ordinal=2,
            required=False,
            options=[],
            conditions=[],
        ),
        SurveyQuestion(
            id="q3",
            question_text="How can we improve?",
            question_type="text",
            ordinal=3,
            required=True,
            options=[],
            conditions=[],
        ),
    ]


class TestQuestionConditionalLogic:
    """Test conditional logic for questions (skip logic, early termination, etc.)"""

    def test_question_has_conditional_structure(self, sample_conditional_questions):
        """Test 001: Question model supports conditional logic data structure"""
        question = sample_conditional_questions[0]

        # Verify question has conditions field
        assert hasattr(question, "conditions"), "Question should have conditions field"
        assert isinstance(question.conditions, list), "Conditions should be a list"
        assert len(question.conditions) == 2, "Should have 2 conditions"

        # Verify condition structure
        condition = question.conditions[0]
        assert "answer_value" in condition, "Condition should have answer_value"
        assert "action" in condition, "Condition should have action"
        assert "target_question_id" in condition, "Condition should have target_question_id"
        assert "end_message" in condition, "Condition should have end_message"

        # Verify specific condition values
        assert condition["answer_value"] == "Very Dissatisfied"
        assert condition["action"] == "end_survey"
        assert condition["target_question_id"] is None
        assert condition["end_message"] is not None

        logger.info("✅ Test 001 passed: Question conditional structure")

    def test_survey_state_tracks_conditional_navigation(
        self, app_state, sample_conditional_questions
    ):
        """Test 002: Survey state can track and execute conditional navigation"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Verify initial state
        assert app_state.survey_step == 1
        current_q = app_state.get_current_question()
        assert current_q.id == "q1"

        # Test method exists to evaluate conditions
        assert hasattr(app_state, "evaluate_question_conditions"), (
            "AppState should have evaluate_question_conditions method"
        )

        logger.info("✅ Test 002 passed: Conditional navigation tracking")

    def test_condition_evaluation_end_survey(self, app_state, sample_conditional_questions):
        """Test 003: Condition evaluation for ending survey early"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Set answer that should end survey
        app_state.set_answer("Very Dissatisfied")

        # Evaluate conditions and check result
        result = app_state.evaluate_question_conditions()

        assert result is not None, "Should return condition result"
        assert result["action"] == "end_survey", "Should indicate end survey action"
        assert result["end_message"] is not None, "Should have end message"

        logger.info("✅ Test 003 passed: End survey condition evaluation")

    def test_condition_evaluation_skip_to_question(self, app_state, sample_conditional_questions):
        """Test 004: Condition evaluation for skipping to specific question"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Set answer that should skip to question 3
        app_state.set_answer("Dissatisfied")

        # Evaluate conditions
        result = app_state.evaluate_question_conditions()

        assert result is not None, "Should return condition result"
        assert result["action"] == "skip_to_question", "Should indicate skip action"
        assert result["target_question_id"] == "q3", "Should target question 3"

        logger.info("✅ Test 004 passed: Skip to question condition evaluation")

    def test_no_conditions_triggered(self, app_state, sample_conditional_questions):
        """Test 005: Normal flow when no conditions are triggered"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Set answer that doesn't trigger any conditions
        app_state.set_answer("Satisfied")

        # Evaluate conditions
        result = app_state.evaluate_question_conditions()

        assert result is None, "Should return None when no conditions triggered"

        logger.info("✅ Test 005 passed: No conditions triggered")


class TestConditionalNavigation:
    """Test execution of conditional navigation"""

    def test_execute_conditional_navigation_end_survey(
        self, app_state, sample_conditional_questions
    ):
        """Test 006: Execute conditional navigation to end survey"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Set answer and apply conditional logic
        app_state.set_answer("Very Dissatisfied")
        app_state.apply_conditional_navigation()

        # Survey should be completed
        assert app_state.survey_completed == True, "Survey should be completed"
        assert hasattr(app_state, "conditional_end_message"), "Should have conditional end message"
        assert app_state.conditional_end_message is not None, "End message should be set"

        logger.info("✅ Test 006 passed: Execute end survey")

    def test_execute_conditional_navigation_skip_question(
        self, app_state, sample_conditional_questions
    ):
        """Test 007: Execute conditional navigation to skip to specific question"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Set answer and apply conditional logic
        app_state.set_answer("Dissatisfied")
        app_state.apply_conditional_navigation()

        # Should skip to question 3
        assert app_state.survey_step == 3, "Should skip to question 3"
        current_q = app_state.get_current_question()
        assert current_q.id == "q3", "Current question should be q3"

        logger.info("✅ Test 007 passed: Execute skip to question")

    def test_normal_navigation_when_no_conditions(self, app_state, sample_conditional_questions):
        """Test 008: Normal navigation when no conditions are triggered"""
        app_state.survey_questions = sample_conditional_questions
        app_state.start_survey()

        # Set answer that doesn't trigger conditions
        app_state.set_answer("Satisfied")
        original_step = app_state.survey_step

        # Apply conditional navigation (should do nothing)
        app_state.apply_conditional_navigation()

        # Should remain on same question
        assert app_state.survey_step == original_step, "Should remain on same question"
        assert app_state.survey_completed == False, "Survey should not be completed"

        logger.info("✅ Test 008 passed: Normal navigation unaffected")

    def test_conditional_navigation_with_question_count_limit(self, app_state):
        """Test 009: End survey after specific number of questions answered"""
        # Create questions with count-based ending condition
        questions_with_count_limit = [
            SurveyQuestion(
                id="q1",
                question_text="Question 1",
                question_type="text",
                ordinal=1,
                required=True,
                conditions=[
                    {
                        "answer_value": "*",  # Special value meaning any answer
                        "action": "end_after_count",
                        "target_question_id": None,
                        "answer_count_limit": 2,
                        "end_message": "Thank you for completing our brief survey!",
                    }
                ],
            ),
            SurveyQuestion(
                id="q2",
                question_text="Question 2",
                question_type="text",
                ordinal=2,
                required=True,
                conditions=[],
            ),
            SurveyQuestion(
                id="q3",
                question_text="Question 3",
                question_type="text",
                ordinal=3,
                required=True,
                conditions=[],
            ),
        ]

        app_state.survey_questions = questions_with_count_limit
        app_state.start_survey()

        # Answer first question
        app_state.set_answer("Answer 1")
        app_state.apply_conditional_navigation()

        # Move to second question manually since we haven't implemented auto-progression yet
        app_state.next_question()
        app_state.set_answer("Answer 2")
        app_state.apply_conditional_navigation()

        # Should end survey after 2 answers
        assert app_state.survey_completed == True, "Survey should end after answer count limit"

        logger.info("✅ Test 009 passed: End survey after answer count")

    def test_conditional_navigation_skip_with_count_limit(self, app_state):
        """Test 010: Skip to question after specific number of questions answered"""
        questions_with_skip_count = [
            SurveyQuestion(
                id="q1",
                question_text="Question 1",
                question_type="text",
                ordinal=1,
                required=True,
                conditions=[
                    {
                        "answer_value": "*",
                        "action": "skip_after_count",
                        "target_question_id": "q4",
                        "answer_count_limit": 2,
                        "end_message": None,
                    }
                ],
            ),
            SurveyQuestion(
                id="q2",
                question_text="Question 2",
                question_type="text",
                ordinal=2,
                required=True,
                conditions=[],
            ),
            SurveyQuestion(
                id="q3",
                question_text="Question 3",
                question_type="text",
                ordinal=3,
                required=True,
                conditions=[],
            ),
            SurveyQuestion(
                id="q4",
                question_text="Question 4",
                question_type="text",
                ordinal=4,
                required=True,
                conditions=[],
            ),
        ]

        app_state.survey_questions = questions_with_skip_count
        app_state.start_survey()

        # Answer first question
        app_state.set_answer("Answer 1")

        # Move to second question and answer
        app_state.next_question()
        app_state.set_answer("Answer 2")
        app_state.apply_conditional_navigation()

        # Should skip to question 4 after 2 answers
        assert app_state.survey_step == 4, "Should skip to question 4 after answer count limit"
        current_q = app_state.get_current_question()
        assert current_q.id == "q4", "Current question should be q4"

        logger.info("✅ Test 010 passed: Skip to question after answer count")
