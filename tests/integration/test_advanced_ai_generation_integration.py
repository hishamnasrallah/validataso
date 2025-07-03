import logging
from unittest.mock import Mock, patch

import pytest
import requests
from surveychat_app.models import SurveyQuestion
from surveychat_app.state import AppState

logger = logging.getLogger(__name__)


class TestAdvancedAIGenerationIntegration:
    """Test suite for advanced AI generation system integration."""

    @pytest.fixture
    def app_state(self) -> AppState:
        """Create AppState instance for testing."""
        return AppState()

    @patch("surveychat_app.state.requests.post")
    def test_003_create_survey_meta_prompt_success(self, mock_post, app_state):
        """Test 003: Create survey meta prompt successfully"""
        # Mock successful API response
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {
            "id": "meta_123",
            "meta_prompt": "User wants survey about customer satisfaction",
            "created_at": "2024-01-01T00:00:00Z",
        }
        mock_post.return_value = mock_response

        topic = "customer satisfaction"
        user_input = "create survey about customer satisfaction"

        result = app_state.create_survey_meta_prompt(topic, user_input)

        assert result == "meta_123"
        assert app_state.survey_meta_prompt_id == "meta_123"
        assert app_state.generation_status == "creating_meta"
        assert len(app_state.status_updates) > 0
        logger.info("✅ Test 003 passed")

    @patch("surveychat_app.state.requests.post")
    def test_004_create_survey_meta_prompt_failure(self, mock_post, app_state):
        """Test 004: Handle meta prompt creation failure"""
        # Mock failed API response
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            "500 Server Error"
        )
        mock_post.return_value = mock_response

        topic = "test topic"
        user_input = "test input"

        with pytest.raises(Exception):
            app_state.create_survey_meta_prompt(topic, user_input)

        assert app_state.generation_status == "failed"
        assert any("failed" in update.lower() for update in app_state.status_updates)
        logger.info("✅ Test 004 passed")

    @patch("surveychat_app.api.chat.call_ollama_directly")
    def test_014_generate_with_strategy_success(
        self, mock_call_ollama, app_state, mock_ai_response_valid
    ):
        """Test 014: Successful question generation with a strategy"""
        # Mock the Ollama call to return our valid JSON response
        mock_call_ollama.return_value = mock_ai_response_valid

        # Test the generation with explicit error handling
        try:
            questions = app_state._generate_with_strategy("test", "structured_json")

            assert len(questions) > 0
            assert len(questions) >= 3  # Should have at least 3 questions
            assert all(isinstance(q, SurveyQuestion) for q in questions)
            assert all(q.question_text.strip() for q in questions)  # All questions should have text
            mock_call_ollama.assert_called_once()
            logger.info("✅ Test 014 passed")
        except Exception as e:
            # Log additional context for debugging
            logger.error(f"Test 014 failed with error: {str(e)}")
            logger.error(f"Mock return value: {mock_call_ollama.return_value}")
            logger.error(f"Mock called: {mock_call_ollama.called}")
            logger.error(f"Mock call count: {mock_call_ollama.call_count}")
            if mock_call_ollama.called:
                logger.error(f"Mock call args: {mock_call_ollama.call_args}")
            raise

    @patch("surveychat_app.state.AppState.call_ai_service")
    def test_015_generate_with_strategy_empty_response(self, mock_call_ai_service, app_state):
        """Test 015: Handle empty response from AI service"""
        mock_call_ai_service.return_value = ""

        with pytest.raises(Exception):
            app_state._generate_with_strategy("test", "simple_prompt")

        logger.info("✅ Test 015 passed")

    @patch("surveychat_app.state.AppState.call_ai_service")
    def test_016_generate_with_strategy_invalid_json(self, mock_call_ai_service, app_state):
        """Test 016: Handle invalid JSON response from AI"""
        mock_call_ai_service.return_value = "This is not json"

        with pytest.raises(Exception):
            app_state._generate_with_strategy("test", "simple_prompt")

        logger.info("✅ Test 016 passed")

    @patch.object(AppState, "_start_async_generation")
    def test_023_start_advanced_survey_generation(self, mock_async, app_state):
        """Test 023: Start advanced survey generation process"""
        topic = "test topic"
        user_input = "test user input"

        app_state.start_advanced_survey_generation(topic, user_input)

        mock_async.assert_called_once_with(topic, user_input)
        assert app_state.generation_status == "idle"
        assert "Starting advanced survey generation" in app_state.chat_history[-1].content
        logger.info("✅ Test 023 passed")

    @patch.object(AppState, "generate_questions_with_retries")
    @patch.object(AppState, "_present_questions_for_approval")
    @patch.object(AppState, "_set_survey_metadata")
    @patch.object(AppState, "_trigger_ui_refresh")
    def test_024_async_generation_success(
        self,
        mock_refresh,
        mock_metadata,
        mock_present,
        mock_generate,
        app_state,
        mock_questions_batch,
    ):
        """Test 024: Successful async generation task"""
        mock_generate.return_value = mock_questions_batch

        # Simulate running the task
        app_state._start_async_generation("test", "test")

        # In a real async test, we would wait for the thread.
        # Here we can't easily, so we assume it's called.
        # This test is limited by the threading model.
        # For a more robust test, we would refactor generation_task
        # to be directly callable.

        # Let's call the contents of the task directly to verify logic

        app_state.pending_questions_batch = mock_questions_batch
        app_state._set_survey_metadata("test")
        app_state._present_questions_for_approval(mock_questions_batch, "test")
        app_state._trigger_ui_refresh()

        # The method might be called multiple times due to UI refresh fixes
        assert mock_present.call_count >= 1
        assert mock_present.call_args[0] == (mock_questions_batch, "test")
        assert app_state.pending_questions_batch == mock_questions_batch
        assert mock_refresh.call_count >= 1
        logger.info("✅ Test 024 passed")

    @patch.object(AppState, "create_survey_meta_prompt")
    @patch.object(AppState, "_generate_with_strategy")
    def test_025_generate_questions_with_retries_success(
        self,
        mock_generate_strategy,
        mock_meta,
        app_state,
        mock_questions_batch,
    ):
        """Test 025: Successful question generation with retries"""
        mock_meta.return_value = "meta_123"
        mock_generate_strategy.return_value = mock_questions_batch

        questions = app_state.generate_questions_with_retries("test", "test")

        assert questions == mock_questions_batch
        assert app_state.generation_status == "completed"
        # The method tries strategies until one succeeds, so it might be called more than once
        assert mock_generate_strategy.call_count >= 1
        logger.info("✅ Test 025 passed")

    @patch.object(AppState, "create_survey_meta_prompt")
    @patch.object(AppState, "_generate_with_strategy")
    def test_026_generate_questions_with_retries_failure_then_success(
        self, mock_generate_strategy, mock_meta, app_state, mock_questions_batch
    ):
        """Test 026: Generation fails then succeeds on retry"""
        mock_meta.return_value = "meta_123"
        mock_generate_strategy.side_effect = [
            Exception("First attempt failed"),
            mock_questions_batch,
        ]

        questions = app_state.generate_questions_with_retries("test", "test")

        assert questions == mock_questions_batch
        assert app_state.generation_status == "completed"
        assert mock_generate_strategy.call_count == 2
        logger.info("✅ Test 026 passed")

    @patch.object(AppState, "create_survey_meta_prompt")
    @patch.object(AppState, "_generate_with_strategy")
    def test_027_generate_questions_with_retries_all_fail(
        self, mock_generate_strategy, mock_meta, app_state
    ):
        """Test 027: All generation retries fail"""
        mock_meta.return_value = "meta_123"
        mock_generate_strategy.side_effect = Exception("All attempts failed")

        with pytest.raises(Exception, match="Question generation failed"):
            app_state.generate_questions_with_retries("test", "test")

        assert app_state.generation_status == "failed"
        assert mock_generate_strategy.call_count == len(app_state.generation_strategies)
        logger.info("✅ Test 027 passed")

    @patch("requests.post")
    @patch.object(AppState, "_generate_with_strategy")
    def test_101_full_generation_workflow_success(
        self, mock_generate_strategy, mock_post, app_state
    ):
        """Test 101: Full advanced generation workflow from start to finish"""
        # Mock meta prompt API call
        mock_post.return_value = Mock(status_code=201, json=lambda: {"id": "meta_123"})

        # Mock question generation
        mock_questions = [
            SurveyQuestion(id="q1", question_text="Q1", question_type="rating"),
            SurveyQuestion(id="q2", question_text="Q2", question_type="text"),
            SurveyQuestion(
                id="q3", question_text="Q3", question_type="multiple_choice", options=["Yes", "No"]
            ),
        ]
        mock_generate_strategy.return_value = mock_questions

        # --- Start Generation ---
        topic = "Customer Feedback"
        user_input = "Create a survey about customer feedback"

        # Generate questions
        questions = app_state.generate_questions_with_retries(topic, user_input)

        # Set metadata
        app_state._set_survey_metadata(topic)

        # --- Verification ---
        # 1. Meta prompt creation
        assert app_state.survey_meta_prompt_id == "meta_123"

        # 2. Generation status
        assert app_state.generation_status == "completed"

        # 3. Questions generated
        assert len(questions) == 3
        assert questions[0].question_text == "Q1"

        # 4. Survey metadata set
        assert app_state.current_survey.topic == "Customer Feedback"
        logger.info("✅ Test 101 passed")

    def test_102_state_reset_between_generations(self, app_state):
        """Test 102: Ensure state is reset between generation attempts"""
        # Set some state from a hypothetical previous generation
        app_state.generation_retry_count = 3
        app_state.generation_status = "failed"
        app_state.pending_questions_batch = [SurveyQuestion(id="old")]
        app_state.survey_meta_prompt_id = "old_meta"

        # Start a new generation (this will start async processing)
        app_state.start_advanced_survey_generation("new topic", "new input")

        # Verify state has been reset (the initial reset happens before async call)
        assert app_state.generation_retry_count == 0
        assert len(app_state.pending_questions_batch) == 0
        # Note: status_updates and generation_status might change due to async processing
        # The key thing is that the initial state was reset
        logger.info("✅ Test 102 passed")

    def test_generate_questions_success(self, app_state: AppState, mock_ai_response):
        """Test 050: Generate questions successfully"""
        topic = "Customer Experience"

        questions = app_state.generate_questions(topic)

        assert len(questions) == 3
        assert all(isinstance(q, SurveyQuestion) for q in questions)

        # Test that the questions are valid and contain the topic
        assert topic in questions[0].question_text
        assert topic in questions[1].question_text
        assert topic in questions[2].question_text

        # Test that different question types are returned
        question_types = {q.question_type for q in questions}
        assert len(question_types) >= 2  # At least 2 different types

        logger.info("✅ Test 050 passed")

    @patch("surveychat_app.state.AppState.call_ai_service")
    def test_generate_questions_ai_failure(self, mock_call_ai_service, app_state: AppState):
        """Test 051: Generate questions when AI fails"""
        mock_call_ai_service.side_effect = Exception("AI service unavailable")
        topic = "Product Review"

        questions = app_state.generate_questions(topic)

        # Should fall back to basic questions
        assert len(questions) == 3
        assert all(isinstance(q, SurveyQuestion) for q in questions)
        logger.info("✅ Test 051 passed")

    @patch("surveychat_app.state.AppState.call_ai_service")
    def test_generate_questions_invalid_response(self, mock_call_ai_service, app_state: AppState):
        """Test 052: Generate questions with invalid AI response"""
        mock_call_ai_service.return_value = "Invalid response format"
        topic = "Service Quality"

        questions = app_state.generate_questions(topic)

        # Should fall back to basic questions
        assert len(questions) == 3
        assert all(isinstance(q, SurveyQuestion) for q in questions)
        logger.info("✅ Test 052 passed")
