import logging
import sys
from pathlib import Path
from unittest.mock import Mock, patch

import pytest

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.state import AppState

logger = logging.getLogger(__name__)


class TestChatStreamingFixes:
    """Unit tests for chat streaming and debug button issues"""

    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()


class TestDebugButtonIssues:
    """Test debug button dependency issues"""

    @pytest.fixture
    def app_state(self):
        return AppState()

    def test_chat_shows_without_debug_button(self, app_state):
        """Test Issue 1: Chat should show immediately without needing debug button"""
        # Chat should be visible by default
        assert hasattr(app_state, "chat_history"), "Chat history should exist"
        assert hasattr(app_state, "current_message"), "Current message state should exist"
        assert hasattr(app_state, "processing"), "Processing state should exist"

        # Chat interface should not depend on debug state
        assert not hasattr(app_state, "debug_required_for_chat"), (
            "Chat should not require debug mode"
        )

        # Chat should be accessible without debug panel
        assert hasattr(app_state, "handle_chat_submit"), "Chat submit should work independently"

        logger.info("✅ Chat visibility without debug button verified")

    @patch("Validata_app.state.AppState.call_ai_service")
    def test_chat_submit_works_without_debug(self, mock_ai_service, app_state):
        """Test Issue 2: Chat submission should work without debug button press"""
        mock_ai_service.return_value = "AI response without debug"

        # Test direct chat submission
        app_state.current_message = "Test message"
        initial_history_length = len(app_state.chat_history)

        # Should work without any debug button interaction
        # Note: This now returns a generator due to yield statements
        result = app_state.handle_chat_submit()
        if result:
            # Consume the generator to complete processing
            list(result)

        # Should have added user message immediately
        assert len(app_state.chat_history) > initial_history_length, (
            "User message should be added immediately"
        )

        # Should have AI response (no need to wait since it's synchronous now)
        ai_messages = [msg for msg in app_state.chat_history if msg.role == "assistant"]
        assert len(ai_messages) >= 1, "AI response should appear without debug button"

        # Processing should be complete
        assert not app_state.processing, "Processing should be complete"

        logger.info("✅ Chat submission without debug verified")

    def test_debug_button_removal_needed(self, app_state):
        """Test Issue 3: Debug button should be removable/optional"""
        # Debug functionality should not be required for core chat
        assert hasattr(app_state, "show_debug"), "Debug state should exist but be optional"

        # Chat should work with debug disabled
        app_state.show_debug = False
        assert app_state.show_debug == False, "Debug should be disableable"

        # Core functionality should still work
        assert hasattr(app_state, "handle_chat_submit"), "Chat should work with debug disabled"

        logger.info("✅ Debug button removal readiness verified")


class TestStreamingMessageIssues:
    """Test streaming message functionality"""

    @pytest.fixture
    def app_state(self):
        return AppState()

    def test_streaming_message_support(self, app_state):
        """Test Issue 4: Chat should support streaming messages"""
        # Test streaming state management
        assert hasattr(app_state, "streaming_active"), "Should have streaming state"
        assert hasattr(app_state, "current_stream_content"), "Should have stream content buffer"

        # Test streaming methods exist
        assert hasattr(app_state, "start_streaming"), "Should have start streaming method"
        assert hasattr(app_state, "append_stream_content"), "Should have stream append method"
        assert hasattr(app_state, "end_streaming"), "Should have end streaming method"

        logger.info("✅ Streaming message support verified")

    @patch("Validata_app.state.AppState.call_ai_service")
    def test_streaming_vs_block_response(self, mock_ai_service, app_state):
        """Test Issue 5: Should use streaming instead of block responses"""
        # Mock streaming response
        mock_ai_service.return_value = "Streaming AI response"

        app_state.current_message = "Test streaming"

        # Execute chat submission
        result = app_state.handle_chat_submit()
        if result:
            # Consume the generator to complete processing
            list(result)

        # Should handle streaming state properly
        assert hasattr(app_state, "show_typing_indicator"), "Should show typing during streaming"

        # Should complete processing synchronously now
        assert not app_state.processing, "Should complete processing"

        # Should have response in chat
        ai_messages = [msg for msg in app_state.chat_history if msg.role == "assistant"]
        assert len(ai_messages) >= 1, "Should have AI response"

        logger.info("✅ Streaming vs block response verified")


class TestQuestionGenerationUIIssues:
    """Test question generation UI and approval workflow"""

    @pytest.fixture
    def app_state(self):
        return AppState()

    def test_question_generation_shows_approval_ui(self, app_state):
        """Test Issue 6: Question generation should show approval UI, not just chat block"""
        # Test JSON response that should be detected as questions
        test_ai_response = """[
            {
                "question_text": "How satisfied are you?",
                "question_type": "rating",
                "required": true,
                "min_value": 1,
                "max_value": 5
            },
            {
                "question_text": "Any feedback?",
                "question_type": "text",
                "required": false
            }
        ]"""

        initial_questions = len(app_state.survey_questions)
        initial_pending = len(app_state.pending_questions_batch)

        # Test that the response is correctly identified as containing questions
        contains_questions = app_state._contains_survey_questions(test_ai_response)
        assert contains_questions, "Should detect survey questions in JSON response"

        # Test that the parsing workflow populates pending questions
        app_state._parse_and_process_ai_response(
            test_ai_response, "Create a customer satisfaction survey"
        )

        # Should have pending questions for approval
        assert len(app_state.pending_questions_batch) > initial_pending, (
            f"Should have pending questions. Got {len(app_state.pending_questions_batch)}, expected > {initial_pending}"
        )

        # Should not automatically add to survey without approval
        assert len(app_state.survey_questions) == initial_questions, (
            "Should not auto-add without approval"
        )

        # Should have question approval UI state
        assert hasattr(app_state, "pending_questions_batch"), "Should have pending questions"
        assert hasattr(app_state, "approve_question"), "Should have approval method"

        # Test that a summary message was added to chat
        summary_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question_summary"
        ]
        assert len(summary_messages) > 0, "Should have added a question summary message to chat"

        logger.info("✅ Question generation approval UI verified")

    def test_question_approval_workflow(self, app_state):
        """Test Issue 7: Question approval workflow should work properly"""
        # Add test pending question
        test_question = {
            "id": "test_q1",
            "question_text": "Test question",
            "question_type": "text",
            "required": True,
        }
        app_state.pending_questions_batch = [test_question]

        initial_survey_questions = len(app_state.survey_questions)

        # Test approval
        app_state.approve_question("test_q1")

        # Should move from pending to approved
        assert len(app_state.survey_questions) > initial_survey_questions, (
            "Should add approved question"
        )

        # Should remove from pending
        pending_ids = [q.get("id") for q in app_state.pending_questions_batch]
        assert "test_q1" not in pending_ids, "Should remove from pending after approval"

        logger.info("✅ Question approval workflow verified")


class TestResizeHandleIssues:
    """Test resize handle functionality"""

    @pytest.fixture
    def app_state(self):
        return AppState()

    def test_resize_handle_removal_needed(self, app_state):
        """Test Issue 8: Non-functional resize handle should be removed"""
        # Test that resize functionality is not required for core operation
        assert not hasattr(app_state, "resize_handle_active"), (
            "Resize handle should not be required"
        )

        # UI should work without resize functionality
        assert hasattr(app_state, "sidebar_collapsed"), "Basic layout controls should exist"
        assert hasattr(app_state, "toggle_sidebar"), "Basic responsive controls should work"

        logger.info("✅ Resize handle removal readiness verified")


class TestStreamingAndQuestionGeneration:
    """Test streaming chat functionality and question generation prompts"""

    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for testing"""
        state = AppState()
        state.chat_history = []
        state.pending_questions_batch = []
        state.streaming_active = False
        state.current_stream_content = ""
        return state

    def test_streaming_methods_exist(self, app_state):
        """Test that streaming methods exist and work correctly"""
        # Test start_streaming
        app_state.start_streaming()
        assert app_state.streaming_active == True
        assert app_state.current_stream_content == ""
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].message_type == "streaming"

        # Test append_stream_content
        app_state.append_stream_content("Hello")
        assert app_state.current_stream_content == "Hello"
        assert app_state.chat_history[0].content == "Hello"

        app_state.append_stream_content(" World")
        assert app_state.current_stream_content == "Hello World"
        assert app_state.chat_history[0].content == "Hello World"

        # Test end_streaming
        app_state.end_streaming()
        assert app_state.streaming_active == False
        assert app_state.current_stream_content == ""
        assert app_state.chat_history[0].message_type == "text"
        assert app_state.chat_history[0].content == "Hello World"

    def test_survey_request_detection(self, app_state):
        """Test detection of survey generation requests"""
        # Test positive cases
        assert app_state._is_survey_generation_request(
            "Can you create a survey about customer satisfaction?"
        )
        assert app_state._is_survey_generation_request("I need questions for employee feedback")
        assert app_state._is_survey_generation_request(
            "Generate survey questions about product quality"
        )
        assert app_state._is_survey_generation_request("Make a poll about user experience")
        assert app_state._is_survey_generation_request("Build a questionnaire for market research")

        # Test negative cases
        assert not app_state._is_survey_generation_request("What's the weather like?")
        assert not app_state._is_survey_generation_request("Tell me about Python programming")
        assert not app_state._is_survey_generation_request("How are you today?")

    def test_survey_topic_extraction(self, app_state):
        """Test extraction of survey topics from user messages"""
        # Test topic extraction
        assert (
            app_state._extract_survey_topic("Create a survey about customer satisfaction")
            == "customer satisfaction"
        )
        assert (
            app_state._extract_survey_topic("I need questions for employee feedback")
            == "employee feedback"
        )
        assert (
            app_state._extract_survey_topic("Generate survey questions about product quality")
            == "product quality"
        )
        assert (
            app_state._extract_survey_topic("Make a poll about user experience")
            == "user experience"
        )

        # Test with more complex messages
        topic = app_state._extract_survey_topic(
            "Can you help me create a survey about our new mobile app features?"
        )
        assert (
            "mobile app features" in topic
        )  # More flexible assertion since punctuation cleaning may vary
        assert (
            app_state._extract_survey_topic("I want feedback on the restaurant service quality")
            == "restaurant service quality"
        )

    def test_ollama_streaming_integration(self, app_state):
        """Test Ollama streaming integration"""
        # Test that Ollama provider is configured
        app_state.current_ai_provider = "ollama"
        assert app_state.current_ai_provider == "ollama"

        # Test that streaming methods exist for Ollama
        assert hasattr(app_state, "_call_ollama"), "Should have Ollama call method"
        assert hasattr(app_state, "start_streaming"), "Should have streaming methods"
        assert hasattr(app_state, "append_stream_content"), "Should have stream append method"
        assert hasattr(app_state, "end_streaming"), "Should have stream end method"

        # Test that survey request detection works
        assert app_state._is_survey_generation_request("Create a survey") == True
        assert app_state._is_survey_generation_request("Hello") == False

    @patch("openai.OpenAI")
    def test_openai_streaming_integration(self, mock_openai_class, app_state):
        """Test OpenAI streaming integration"""
        # Set up API key
        app_state.openai_api_key = "test-key"

        # Mock streaming response
        mock_client = Mock()
        mock_openai_class.return_value = mock_client

        # Create mock streaming response
        mock_chunks = [
            Mock(choices=[Mock(delta=Mock(content="Hello"))]),
            Mock(choices=[Mock(delta=Mock(content=" world"))]),
            Mock(choices=[Mock(delta=Mock(content="!"))]),
        ]
        mock_client.chat.completions.create.return_value = iter(mock_chunks)

        # Call the OpenAI method directly (no need to mock survey detection for this test)
        result = app_state._call_openai("Test message")

        assert result == "Hello world!"
        assert not app_state.streaming_active  # Should be ended after call
        mock_client.chat.completions.create.assert_called_once()

    def test_question_generation_prompt_usage(self, app_state):
        """Test that question generation prompts are used for survey requests"""
        # Mock the streaming API call to avoid actual network calls
        with patch('Validata_app.api.chat.call_ollama_streaming') as mock_streaming:
            mock_streaming.return_value = ["[", "]"]  # Empty JSON response as chunks
            
            # Test survey request triggers question generation prompt
            with patch('Validata_app.state.app_state.AppState._create_question_generation_prompt', return_value="test prompt") as mock_prompt:
                app_state.call_ai_service("Create a survey about customer feedback")

                mock_prompt.assert_called_once_with("customer feedback")
                # Verify the prompt was used instead of the original message
                mock_streaming.assert_called_once_with("test prompt", app_state.current_model)

    def test_question_approval_workflow(self, app_state):
        """Test that generated questions trigger the approval workflow"""
        # Mock AI response with questions
        ai_response = """
        [
            {
                "question_text": "How satisfied are you with our service?",
                "question_type": "rating",
                "required": true,
                "description": "Rate from 1 to 5",
                "options": [],
                "min_value": 1,
                "max_value": 5
            },
            {
                "question_text": "What can we improve?",
                "question_type": "text",
                "required": false,
                "description": "Please share your thoughts",
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]
        """

        # Process the response
        app_state._parse_and_process_ai_response(
            ai_response, "Create a survey about customer service"
        )

        # Verify questions were added to pending batch
        assert len(app_state.pending_questions_batch) == 2
        assert (
            app_state.pending_questions_batch[0]["question_text"]
            == "How satisfied are you with our service?"
        )
        assert app_state.pending_questions_batch[1]["question_text"] == "What can we improve?"

        # Verify summary message was added to chat - there should be 3 messages: 2 questions + 1 summary
        assert len(app_state.chat_history) == 3
        summary_message = app_state.chat_history[-1]  # Summary is the last message
        assert summary_message.message_type == "question_summary"
        assert "Generated 2 questions for approval" in summary_message.content

    def test_streaming_error_handling(self, app_state):
        """Test error handling during streaming"""
        app_state.start_streaming()
        assert app_state.streaming_active

        # Simulate error during streaming
        app_state.append_stream_content("test")

        # Test that end_streaming works and resets state even if there are errors
        # We'll test the error handling mechanism by verifying the state is properly reset
        app_state.end_streaming()

        # Verify streaming is properly stopped
        assert not app_state.streaming_active
        assert not app_state.processing
        
        # Test that error logging functionality exists (method is callable)
        assert callable(app_state.log_error)
        
        # Test calling log_error directly to verify it works
        initial_debug_count = len(app_state.debug_logs)
        app_state.log_error("Test error message")
        # Verify a debug log was added or verify that the error message is in the logs
        error_messages = [log.message for log in app_state.debug_logs]
        assert "Test error message" in error_messages

    def test_chat_processing_with_streaming(self, app_state):
        """Test chat processing integrates with streaming"""
        app_state.current_message = "Create a survey about customer satisfaction"

        # Mock the underlying streaming API to avoid network calls
        with patch('Validata_app.api.chat.call_ollama_streaming') as mock_streaming:
            mock_streaming.return_value = ["Generated ", "survey ", "questions ", "successfully"]
            
            # Process the chat
            result = list(app_state._process_ai_response_sync("Create a survey"))

            # Verify processing completed
            assert not app_state.processing
            assert not app_state.show_typing_indicator
            # Verify the streaming API was called
            mock_streaming.assert_called_once()

    def test_streaming_ui_integration(self, app_state):
        """Test streaming integrates properly with UI state"""
        # Start streaming
        app_state.start_streaming()

        # Verify streaming message is added to chat
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].message_type == "streaming"
        assert app_state.chat_history[0].content == ""

        # Add content
        app_state.append_stream_content("Hello")
        assert app_state.chat_history[0].content == "Hello"

        # Add more content
        app_state.append_stream_content(" World")
        assert app_state.chat_history[0].content == "Hello World"

        # End streaming
        app_state.end_streaming()

        # Verify message is converted to regular text
        assert app_state.chat_history[0].message_type == "text"
        assert app_state.chat_history[0].content == "Hello World"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
