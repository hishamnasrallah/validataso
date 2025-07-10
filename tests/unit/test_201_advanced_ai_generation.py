"""Unit tests for advanced generation."""

import logging
import sys
from pathlib import Path

import pytest

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.models import SurveyQuestion
from Validata_app.state import AppState

logger = logging.getLogger(__name__)


MAX_UPDATE_LIMIT = 10
SIMPLE_STRATEGY_PROMPT_LIMIT = 500
VALIDATED_QUESTIONS_LIMIT = 3

VALID_QUESTIONS_LENGTH = 2
VALID_QUESTIONS_MIN_VALUE_0 = 1
VALID_QUESTIONS_MAX_VALUE_0 = 5
VALID_QUESTIONS_MIN_VALUE_1 = 0
VALID_QUESTIONS_MAX_VALUE_1 = 10


class TestAdvancedAIGeneration:
    """Test suite for advanced AI generation system."""

    @pytest.fixture
    def app_state(self) -> AppState:
        """Create AppState instance for testing."""
        return AppState()

    @pytest.fixture
    def mock_questions_batch(self) -> list:
        """Mock questions batch for testing."""
        return [
            SurveyQuestion(
                id="gen_1_abc123",
                question_text="How satisfied are you with our product?",
                question_type="rating",
                ordinal=1,
                required=True,
                description="Rate from 1 to 5",
                min_value=1,
                max_value=5,
            ),
            SurveyQuestion(
                id="gen_2_def456",
                question_text="What features do you use most?",
                question_type="multiple_choice",
                ordinal=2,
                required=True,
                options=["Feature A", "Feature B", "Feature C"],
            ),
            SurveyQuestion(
                id="gen_3_ghi789",
                question_text="Any additional feedback?",
                question_type="text",
                ordinal=3,
                required=False,
                description="Please share your thoughts",
            ),
        ]

    @pytest.fixture
    def mock_ai_response_valid(self) -> list:
        """Mock valid AI response JSON."""
        return """[
            {
                "question_text": "How satisfied are you with our customer service?",
                "question_type": "rating",
                "description": "Rate from 1 (very poor) to 5 (excellent)",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 5
            },
            {
                "question_text": "Which services do you use?",
                "question_type": "multiple_choice",
                "description": "Select all that apply",
                "required": true,
                "options": ["Support", "Sales", "Technical", "Billing"],
                "min_value": null,
                "max_value": null
            },
            {
                "question_text": "How can we improve?",
                "question_type": "text",
                "description": "Your suggestions are valuable",
                "required": false,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]"""

    def test_add_status_update(self, app_state: AppState) -> None:
        """Test add status update functionality."""
        message = "Testing status update"
        app_state.add_status_update(message)

        assert len(app_state.status_updates) == 1
        assert message in app_state.status_updates[0]
        assert "Testing status update" in app_state.status_updates[0]
        logger.info("✅ Test 001 passed")

    def test_status_update_limit(self, app_state: AppState) -> None:
        """Test status update limit (max 10)."""
        # Add 15 updates
        for i in range(15):
            app_state.add_status_update(f"Update {i}")

        assert len(app_state.status_updates) == MAX_UPDATE_LIMIT
        assert "Update 14" in app_state.status_updates[-1]
        assert "Update 5" in app_state.status_updates[0]
        logger.info("✅ Test 002 passed")

    def test_create_strategy_prompt_structured_json(self, app_state: AppState) -> None:
        """Test create structured JSON strategy prompt."""
        topic = "product feedback"
        strategy = "structured_json"

        prompt = app_state.create_strategy_prompt(topic, strategy)

        assert topic in prompt
        assert "JSON ONLY" in prompt
        assert "rating questions" in prompt
        assert "multiple choice questions" in prompt
        assert "text questions" in prompt
        assert "yes/no question" in prompt
        logger.info("✅ Test 003 passed")

    def test_create_strategy_prompt_conversational(self, app_state: AppState) -> None:
        """Test create conversational strategy prompt."""
        topic = "employee experience"
        strategy = "conversational"

        prompt = app_state.create_strategy_prompt(topic, strategy)

        assert topic in prompt
        assert "friendly survey" in prompt
        assert "conversational" in prompt
        assert "JSON ONLY" in prompt
        logger.info("✅ Test 004 passed")

    def test_create_strategy_prompt_step_by_step(self, app_state: AppState) -> None:
        """Test creating step-by-step strategy prompt."""
        topic = "website usability"
        strategy = "step_by_step"

        prompt = app_state.create_strategy_prompt(topic, strategy)

        assert topic in prompt
        assert "Step 1:" in prompt
        assert "Step 2:" in prompt
        assert "Step 3:" in prompt
        assert "Step 4:" in prompt
        logger.info("✅ Test 005 passed")

    def test_create_strategy_prompt_example_based(self, app_state: AppState) -> None:
        """Test creating example-based strategy prompt."""
        topic = "mobile app feedback"
        strategy = "example_based"

        prompt = app_state.create_strategy_prompt(topic, strategy)

        assert topic in prompt
        assert "Example format:" in prompt
        assert "question_text" in prompt
        assert "question_type" in prompt
        logger.info("✅ Test 006 passed")

    def test_create_strategy_prompt_simple(self, app_state: AppState) -> None:
        """Test creating simple strategy prompt."""
        topic = "service quality"
        strategy = "simple_prompt"

        prompt = app_state.create_strategy_prompt(topic, strategy)

        assert topic in prompt
        assert "JSON ONLY" in prompt
        assert len(prompt) < SIMPLE_STRATEGY_PROMPT_LIMIT  # Should be shorter than other strategies
        logger.info("✅ Test 007 passed")

    def test_validate_generated_questions_valid(
        self,
        app_state: AppState,
        mock_questions_batch: list[dict],
    ) -> None:
        """Test validating valid generated questions."""
        topic = "test topic"

        valid_questions = app_state.validate_generated_questions(mock_questions_batch, topic)

        assert len(valid_questions) == VALIDATED_QUESTIONS_LIMIT
        assert all(q.id.startswith("gen_") for q in valid_questions)
        assert all(q.ordinal > 0 for q in valid_questions)
        logger.info("✅ Test 008 passed")

    def test_validate_generated_questions_invalid_text(self, app_state: AppState) -> None:
        """Test handling questions with invalid text."""
        invalid_questions = [
            SurveyQuestion(id="q1", question_text="", question_type="text"),
            SurveyQuestion(id="q2", question_text="   ", question_type="text"),
            SurveyQuestion(id="q3", question_text="ab", question_type="text"),  # Too short
            SurveyQuestion(id="q4", question_text="Valid question here", question_type="text"),
        ]

        valid_questions = app_state.validate_generated_questions(invalid_questions, "test")

        assert len(valid_questions) == 1
        assert valid_questions[0].question_text == "Valid question here"
        logger.info("✅ Test 009 passed")

    def test_validate_generated_questions_rating_defaults(self, app_state: AppState) -> None:
        """Test applying rating question defaults."""
        rating_questions = [
            SurveyQuestion(id="q1", question_text="Rate this", question_type="rating"),
            SurveyQuestion(
                id="q2",
                question_text="Rate that",
                question_type="rating",
                min_value=0,
                max_value=10,
            ),
        ]

        valid_questions = app_state.validate_generated_questions(rating_questions, "test")

        assert len(valid_questions) == VALID_QUESTIONS_LENGTH
        assert valid_questions[0].min_value == VALID_QUESTIONS_MIN_VALUE_0
        assert valid_questions[0].max_value == VALID_QUESTIONS_MAX_VALUE_0
        assert valid_questions[1].min_value == VALID_QUESTIONS_MIN_VALUE_1
        assert valid_questions[1].max_value == VALID_QUESTIONS_MAX_VALUE_1
        logger.info("✅ Test 010 passed")

    def test_validate_generated_questions_multiple_choice_conversion(
        self,
        app_state: AppState,
    ) -> None:
        """Test converting multiple choice to text if options are invalid."""
        mc_questions = [
            SurveyQuestion(
                id="q1",
                question_text="Choose one",
                question_type="multiple_choice",
                options=[],
            ),
            SurveyQuestion(
                id="q2",
                question_text="Choose another",
                question_type="multiple_choice",
                options=["One"],
            ),
        ]

        valid_questions = app_state.validate_generated_questions(mc_questions, "test")

        assert len(valid_questions) == 2
        assert all(q.question_type == "text" for q in valid_questions)
        logger.info("✅ Test 011 passed")

    def test_format_question_for_approval_rating(self, app_state: AppState):
        """Test format rating question for approval."""
        question = SurveyQuestion(
            question_text="Rate our service",
            question_type="rating",
            description="1-5",
            min_value=1,
            max_value=5,
            required=True,
        )

        formatted = app_state._format_question_for_approval(question, 1)

        assert "Rate our service" in formatted
        assert "Rating Scale (1-5)" in formatted
        assert "Required" in formatted
        assert "Question 1:" in formatted
        logger.info("✅ Test 017 passed")

    def test_format_question_for_approval_multiple_choice(self, app_state):
        """Test 018: Format multiple choice question for approval"""
        question = SurveyQuestion(
            question_text="What's your favorite color?",
            question_type="multiple_choice",
            options=["Red", "Green", "Blue"],
        )

        formatted = app_state._format_question_for_approval(question, 2)

        assert "What's your favorite color?" in formatted
        assert "Multiple Choice" in formatted
        assert "Red, Green, Blue" in formatted
        logger.info("✅ Test 018 passed")

    def test_format_question_for_approval_text(self, app_state):
        """Test 019: Format text question for approval"""
        question = SurveyQuestion(
            question_text="Any feedback?", question_type="text", description="Share your thoughts"
        )

        formatted = app_state._format_question_for_approval(question, 3)

        assert "Any feedback?" in formatted
        assert "Text Input" in formatted
        assert "Share your thoughts" in formatted
        logger.info("✅ Test 019 passed")

    def test_approve_question_batch(self, app_state: AppState, mock_questions_batch) -> None:
        """Test 020: Approve a batch of questions."""
        app_state.pending_questions_batch = mock_questions_batch
        app_state.current_survey.title = "Test Survey"
        batch_id = "batch123"

        app_state.approve_question_batch(batch_id)

        assert len(app_state.survey_questions) == 3
        assert (
            app_state.survey_questions[0].question_text == "How satisfied are you with our product?"
        )
        assert app_state.generation_status == "completed"
        assert len(app_state.chat_history) > 0
        assert "approved" in app_state.chat_history[-1].content.lower()
        logger.info("✅ Test 020 passed")

    def test_reject_question_batch(self, app_state, mock_questions_batch):
        """Test 021: Reject a batch of questions"""
        app_state.pending_questions_batch = mock_questions_batch
        batch_id = "batch456"

        app_state.reject_question_batch(batch_id)

        assert len(app_state.pending_questions_batch) == 0
        assert app_state.generation_status == "idle"
        assert len(app_state.chat_history) > 0
        assert "rejected" in app_state.chat_history[-1].content.lower()

        logger.info("✅ Test 021 passed")

    def test_get_generation_status_summary(self, app_state):
        """Test 022: Get generation status summary"""
        app_state.generation_status = "generating"
        app_state.current_generation_strategy = "test_strategy"
        app_state.generation_retry_count = 2
        app_state.max_generation_retries = 5
        app_state.approved_questions_count = 10
        app_state.rejected_questions_count = 3

        summary = app_state.get_generation_status_summary()

        assert summary["status"] == "generating"
        assert summary["current_strategy"] == "test_strategy"
        assert summary["retry_count"] == 2
        assert summary["max_retries"] == 5
        assert summary["approved_count"] == 10
        assert summary["rejected_count"] == 3
        logger.info("✅ Test 022 passed")

    def test_process_survey_generation_advanced(self, app_state):
        """Test 028: Advanced survey generation process"""
        # Test the current advanced generation workflow
        topic = "customer satisfaction"
        strategy = "structured_json"

        # Start the generation process
        app_state.start_advanced_survey_generation(topic, strategy)

        # Verify generation results
        assert app_state.generation_retry_count == 0
        assert len(app_state.pending_questions_batch) > 0  # Should have generated questions
        assert len(app_state.chat_history) > 0
        assert "Starting advanced survey generation" in app_state.chat_history[-1].content
        
        # Verify the questions are properly formatted for approval
        for question in app_state.pending_questions_batch:
            assert isinstance(question, dict)
            assert "question_text" in question
            assert "question_type" in question
        
        logger.info("✅ Test 028 passed")

    def test_process_survey_generation_no_keywords(self, app_state: AppState) -> None:
        """Test generatiing with minimal topic information."""
        # Test generation with a very simple topic
        topic = "feedback"
        user_input = "survey"

        # This should still work with the current system
        app_state.start_advanced_survey_generation(topic, user_input)

        # Verify the process started
        assert len(app_state.chat_history) > 0
        assert "Starting advanced survey generation" in app_state.chat_history[-1].content
        logger.info("✅ Test 029 passed")

    def test_process_survey_generation_short_topic(self, app_state: AppState) -> None:
        """Test generating with short topic."""
        # Test generation with a very short topic
        topic = "AI"
        user_input = "AI survey"

        # This should still work with the current system
        app_state.start_advanced_survey_generation(topic, user_input)

        # Verify the process started
        assert len(app_state.chat_history) > 0
        assert "Starting advanced survey generation" in app_state.chat_history[-1].content
        logger.info("✅ Test 030 passed")
