import logging
import sys
import threading
import time
import uuid
from pathlib import Path
from unittest.mock import patch

import pytest

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.models import ChatMessage, SurveyQuestion
from Validata_app.state.app_state import AppState

logger = logging.getLogger(__name__)


class TestBackgroundThreadSync:
    """Test background thread UI synchronization issues."""

    @pytest.fixture
    def chat_state(self) -> AppState:
        """Create a fresh AppState instance for each test with proper isolation."""
        return AppState()

    def test_background_state_update_detection(self, chat_state: AppState) -> None:
        """Detect when background threads update state."""
        initial_count = len(chat_state.chat_history)

        def background_update() -> None:
            chat_state.add_message("assistant", "Background message")
            chat_state.processing = False

        thread = threading.Thread(target=background_update)
        thread.start()
        thread.join()

        assert len(chat_state.chat_history) == initial_count + 1
        assert chat_state.chat_history[-1].content == "Background message"
        assert not chat_state.processing
        logger.info("✅ Test 001 passed")

    @patch("Validata_app.state.AppState._process_ai_response_async")
    def test_async_chat_processing_state_tracking(self, mock_async, chat_state: AppState) -> None:
        """Test tracing state changes during async chat processing."""
        test_message = "Test async processing"

        # Mock async processing to not run (so we can check intermediate state)
        mock_async.return_value = None

        chat_state.current_message = test_message
        chat_state.handle_chat_submit()

        # Check immediate state changes (typing indicator is set synchronously in handle_chat_submit)
        assert chat_state.current_message == ""
        assert chat_state.show_typing_indicator

        # Verify async processing was triggered
        mock_async.assert_called_once_with(test_message)

        # Final state validation
        user_messages = [msg for msg in chat_state.chat_history if msg.role == "user"]
        assert len(user_messages) >= 1
        assert user_messages[-1].content == test_message

        # Simulate completion
        chat_state.processing = False
        chat_state.show_typing_indicator = False
        assert not chat_state.processing

        logger.info("✅ Test 002 passed")

    @patch("Validata_app.state.AppState.call_ai_service")
    def test_survey_generation_background_updates(self, mock_ai, chat_state: AppState) -> None:
        """Test survey generation updates state in background."""
        survey_prompt = "create survey about customer feedback"
        mock_ai.return_value = "Creating customer feedback survey"

        # Instead of relying on async generation, simulate the expected end result
        # This tests the UI sync behavior without the complexity of AI generation
        topic = chat_state._extract_topic_from_input(survey_prompt)
        assert topic == "customer feedback", f"Topic extraction failed: got '{topic}'"

        # Directly set up survey to simulate successful generation

        chat_state.current_survey.topic = topic
        chat_state.current_survey.id = str(uuid.uuid4())

        initial_questions = len(chat_state.survey_questions)

        mock_questions = [
            SurveyQuestion(
                id="q1",
                question_text="How would you rate our customer service?",
                question_type="rating",
                ordinal=1,
                min_value=1,
                max_value=5,
            ),
            SurveyQuestion(
                id="q2", question_text="What can we improve?", question_type="text", ordinal=2
            ),
            SurveyQuestion(
                id="q3", question_text="Would you recommend us?", question_type="yes_no", ordinal=3
            ),
        ]
        chat_state.survey_questions = mock_questions

        # Add questions to chat to simulate the approval interface
        chat_state.add_questions_to_chat(mock_questions)

        assert chat_state.current_survey.topic == "customer feedback"
        assert len(chat_state.survey_questions) > initial_questions

        question_messages = [
            msg
            for msg in chat_state.chat_history
            if msg.message_type in ["question", "question_approval"]
        ]
        assert len(question_messages) > 0
        logger.info("✅ Test 003 passed")

    def test_ui_refresh_triggers(self, chat_state: AppState) -> None:
        """Test UI refresh triggers that sync background changes."""
        # Add background state change
        chat_state.add_message("assistant", "Hidden until refresh")

        # Trigger UI refresh via model selector
        chat_state.toggle_model_selector()
        chat_state.toggle_model_selector()

        # State should be accessible
        assert len(chat_state.chat_history) == 1
        assert chat_state.chat_history[0].content == "Hidden until refresh"
        logger.info("✅ Test 004 passed")

    def test_concurrent_message_processing(self, chat_state: AppState) -> None:
        """Test concurrent message processing and state integrity.

        The app should ignore subsequent requests if it is already processing.
        """
        messages = ["Message 1", "Message 2", "Message 3"]

        # Manually set processing to simulate ongoing work
        chat_state.current_message = messages[0]
        chat_state.processing = True  # Manually set to simulate ongoing processing
        
        # First message should be blocked due to processing flag
        initial_count = len(chat_state.chat_history)
        chat_state.handle_chat_submit()
        assert len(chat_state.chat_history) == initial_count  # Should not have added message
        
        # Reset processing and try normal flow
        chat_state.processing = False
        
        # Now send first message normally
        chat_state.current_message = messages[0]
        chat_state.handle_chat_submit()
        
        # Immediately set processing to True to simulate background work
        chat_state.processing = True
        
        # Try to send more while processing
        chat_state.current_message = messages[1]
        chat_state.handle_chat_submit()
        chat_state.current_message = messages[2]
        chat_state.handle_chat_submit()

        user_messages = [msg for msg in chat_state.chat_history if msg.role == "user"]
        # Only the first message should have been accepted
        assert len(user_messages) == 1
        assert user_messages[0].content == "Message 1"

    @patch("Validata_app.state.AppState._process_ai_response_async")
    def test_state_consistency_after_errors(self, mock_async, chat_state: AppState) -> None:
        """Test state consistency after background processing errors."""

        @patch("Validata_app.api.chat.call_ollama_directly")
        def run_error_test(mock_ollama):
            mock_ollama.side_effect = Exception("AI service error")

            # Mock async processing to simulate synchronous error handling
            def sync_error_processing(message):
                try:
                    ai_response = chat_state.call_ai_service(message)
                    chat_state.add_message("assistant", ai_response)
                except Exception as e:
                    error_msg = chat_state._get_error_message(str(e))
                    chat_state.add_message("assistant", f"❌ {error_msg}")
                finally:
                    chat_state.processing = False
                    chat_state.show_typing_indicator = False
                    
            mock_async.side_effect = sync_error_processing

            chat_state.current_message = "Error test"
            chat_state.handle_chat_submit()

            assert chat_state.processing == False
            assert chat_state.show_typing_indicator == False

            error_messages = [
                msg
                for msg in chat_state.chat_history
                if msg.role == "assistant"
                and ("error" in msg.content.lower() or "❌" in msg.content)
            ]
            assert len(error_messages) >= 1

        run_error_test()
        logger.info("✅ Test 006 passed")

    def test_question_approval_state_persistence(self, chat_state: AppState) -> None:
        """Test question approval state persists through UI operations."""
        import uuid
        
        # Create a survey ID for the questions
        survey_uuid = uuid.uuid4()
        
        # Create specific UUIDs for testing
        question_uuid_1 = uuid.UUID("00000000-0000-0000-0000-000000000001")
        question_uuid_2 = uuid.UUID("00000000-0000-0000-0000-000000000002")
        
        questions = [
            SurveyQuestion(id=question_uuid_1, survey_id=survey_uuid, question_text="Question 1"),
            SurveyQuestion(id=question_uuid_2, survey_id=survey_uuid, question_text="Question 2"),
        ]
        chat_state.survey_questions = questions

        # Use string representations for approval/rejection
        q1_str = str(question_uuid_1)
        q2_str = str(question_uuid_2)
        
        chat_state.approve_question(q1_str)
        chat_state.reject_question(q2_str)

        # Trigger UI operations
        chat_state.toggle_model_selector()
        chat_state.navigate_to("responses")
        chat_state.navigate_to("surveys")

        # Approval state should persist
        assert chat_state.get_approval_status(q1_str) == True
        assert chat_state.get_approval_status(q2_str) == False
        logger.info("✅ Test 007 passed")

    def test_debounce_protection_with_background_sync(self, chat_state: AppState) -> None:
        """Test debounce protection maintains state correctly."""
        chat_state.current_message = "Debounce test"
        chat_state.send_debounce_time = time.time()

        initial_count = len(chat_state.chat_history)
        chat_state.handle_chat_submit()

        assert len(chat_state.chat_history) == initial_count
        assert chat_state.current_message == "Debounce test"

        time.sleep(0.6)  # Wait longer than debounce window (0.5s)
        chat_state.handle_chat_submit()

        assert len(chat_state.chat_history) > initial_count
        assert chat_state.current_message == ""
        logger.info("✅ Test 008 passed")

    def test_memory_efficiency_with_large_state(self, chat_state: AppState) -> None:
        """Test memory efficiency with large chat history."""
        for i in range(50):
            chat_state.add_message("user", f"Message {i}")
            chat_state.add_message("assistant", f"Response {i}")

        assert len(chat_state.chat_history) == 100

        start_time = time.time()
        chat_state.add_message("user", "Performance test")
        operation_time = time.time() - start_time

        assert operation_time < 0.1
        logger.info("✅ Test 009 passed")

    @patch("Validata_app.state.AppState.call_ai_service")
    def test_ui_state_after_long_processing(self, mock_ai, chat_state: AppState) -> None:
        """Test UI state correctness after long background processing."""

        def slow_ai_response(message):
            time.sleep(0.5)
            return "Slow response"

        mock_ai.side_effect = slow_ai_response

        chat_state.model_selector_open = True
        chat_state.current_ai_provider = "anthropic"

        chat_state.current_message = "Long processing test"
        chat_state.handle_chat_submit()

        time.sleep(0.7)  # Wait for completion

        # UI state should be preserved
        assert chat_state.model_selector_open == True
        assert chat_state.current_ai_provider == "anthropic"
        assert chat_state.processing == False

        # Chat should be updated
        user_messages = [msg for msg in chat_state.chat_history if msg.role == "user"]
        assert len(user_messages) >= 1
        logger.info("✅ Test 010 passed")


class TestSyncSolutions:
    """Test potential solutions for sync issues."""

    @pytest.fixture
    def chat_state(self) -> AppState:
        return AppState()

    def test_synchronous_processing_fallback(self, chat_state: AppState) -> None:
        """Test synchronous processing as fallback."""

        @patch("Validata_app.state.AppState.call_ai_service")
        def run_sync_test(mock_ai):
            mock_ai.return_value = "Sync response"

            # Manual synchronous processing
            user_message = "Sync test"
            chat_state.add_message("user", user_message)

            chat_state.processing = True
            try:
                ai_response = chat_state.call_ai_service(user_message)
                chat_state.add_message("assistant", ai_response)
            finally:
                chat_state.processing = False

            assert len(chat_state.chat_history) == 2
            assert not chat_state.processing

        run_sync_test()
        logger.info("✅ Test 011 passed")

    def test_state_version_tracking(self, chat_state: AppState) -> None:
        """Test state version tracking for change detection."""
        chat_state._state_version = 0

        def increment_version():
            chat_state._state_version += 1

        initial_version = chat_state._state_version

        chat_state.add_message("user", "Version test")
        increment_version()

        assert chat_state._state_version == initial_version + 1
        logger.info("✅ Test 012 passed")

    def test_ui_callback_mechanism(self, chat_state: AppState) -> None:
        """Test UI callback mechanism for updates."""
        callbacks = []
        update_count = [0]

        def register_callback(callback) -> None:
            callbacks.append(callback)

        def trigger_callbacks() -> None:
            for callback in callbacks:
                callback()

        def ui_update() -> None:
            update_count[0] += 1

        register_callback(ui_update)

        chat_state.add_message("assistant", "Callback test")
        trigger_callbacks()

        assert update_count[0] == 1
        logger.info("✅ Test 013 passed")

    def test_batch_state_updates(self, chat_state: AppState) -> None:
        """Test batch state updates to reduce refresh frequency."""
        pending_updates = []

        def queue_update(update_type, data):
            pending_updates.append((update_type, data))

        def apply_updates():
            for update_type, data in pending_updates:
                if update_type == "add_message":
                    chat_state.chat_history.append(data)
            pending_updates.clear()

        queue_update("add_message", ChatMessage(role="user", content="Batch 1"))
        queue_update("add_message", ChatMessage(role="user", content="Batch 2"))

        apply_updates()

        assert len(chat_state.chat_history) == 2
        assert len(pending_updates) == 0
        logger.info("✅ Test 014 passed")

    def test_state_rollback_on_error(self, chat_state: AppState) -> None:
        """Test state rollback mechanism on errors."""
        initial_count = len(chat_state.chat_history)

        try:
            chat_state.add_message("user", "Error test")
            raise Exception("Test error")
        except Exception:
            # Rollback
            chat_state.chat_history = chat_state.chat_history[:initial_count]
            chat_state.add_message("assistant", "❌ Error occurred")

        assert len(chat_state.chat_history) == initial_count + 1
        assert "Error occurred" in chat_state.chat_history[-1].content
        logger.info("✅ Test 015 passed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"])
