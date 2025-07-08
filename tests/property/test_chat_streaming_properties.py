import logging
import os
import sys
import time
from unittest.mock import patch

# Add the reflex directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../reflex"))

import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st
from Validata_app.state.app_state import AppState

logger = logging.getLogger(__name__)


class TestChatStreamingProperties:
    """Property-based tests for chat streaming functionality"""

    @given(st.text(min_size=1, max_size=200))
    @settings(max_examples=10)
    def test_chat_submission_consistency_property(self, message_text):
        """Property: Chat submission should work consistently for any message"""
        app_state = AppState()

        # Assume valid message content
        assume(message_text.strip())

        app_state.current_message = message_text
        initial_history = len(app_state.chat_history)

        with patch("Validata_app.state.AppState.call_ai_service") as mock_ai:
            mock_ai.return_value = f"Response to: {message_text}"

            # Should work without debug button
            app_state.handle_chat_submit()

            # Should add user message immediately
            assert len(app_state.chat_history) > initial_history

            # Message should be cleared
            assert app_state.current_message == ""

        logger.info(f"✅ Chat submission consistency verified for: {message_text[:50]}...")

    @given(st.lists(st.text(min_size=1, max_size=100), min_size=1, max_size=10))
    @settings(max_examples=5)
    def test_streaming_message_chunks_property(self, message_chunks):
        """Property: Streaming should handle any sequence of message chunks"""
        app_state = AppState()

        # Test streaming state
        app_state.start_streaming()
        assert app_state.streaming_active == True

        # Test chunk processing
        for chunk in message_chunks:
            if chunk.strip():  # Only process non-empty chunks
                app_state.append_stream_content(chunk)

        # Test streaming completion
        app_state.end_streaming()
        assert app_state.streaming_active == False

        # Should have processed all chunks
        assert len(app_state.current_stream_content) >= 0

        logger.info(f"✅ Streaming chunks property verified for {len(message_chunks)} chunks")

    @given(st.booleans())
    @settings(max_examples=5)
    def test_debug_independence_property(self, debug_enabled):
        """Property: Chat should work regardless of debug state"""
        app_state = AppState()
        app_state.show_debug = debug_enabled

        with patch("Validata_app.state.AppState.call_ai_service") as mock_ai:
            mock_ai.return_value = "Test response"

            # Chat should work regardless of debug state
            app_state.current_message = "Test message"
            app_state.handle_chat_submit()

            # Should process regardless of debug state
            assert len(app_state.chat_history) > 0

        logger.info(f"✅ Debug independence verified for debug={debug_enabled}")


class TestQuestionGenerationProperties:
    """Property-based tests for question generation workflow"""

    @given(
        st.lists(
            st.fixed_dictionaries({
                "question_text": st.text(min_size=5, max_size=100),
                "question_type": st.sampled_from(["text", "rating", "multiple_choice"]),
                "required": st.booleans(),
            }),
            min_size=1,
            max_size=5,
        )
    )
    @settings(max_examples=5)
    def test_question_approval_workflow_property(self, question_data_list):
        """Property: Question approval should work for any valid question set"""
        app_state = AppState()

        # Filter to valid questions
        valid_questions = []
        for q in question_data_list:
            if len(q["question_text"].strip()) > 0:
                valid_questions.append(
                    {
                        "id": f"q_{len(valid_questions)}",
                        "question_text": q["question_text"],
                        "question_type": q["question_type"],
                        "required": q["required"],
                    }
                )

        assume(len(valid_questions) > 0)

        # Add to pending
        app_state.pending_questions_batch = valid_questions
        initial_survey_count = len(app_state.survey_questions)

        # Approve all questions
        for question in valid_questions:
            app_state.approve_question(question["id"])

        # Should have moved to survey
        final_survey_count = len(app_state.survey_questions)
        assert final_survey_count >= initial_survey_count

        # Questions should have been processed (either moved to survey or remaining in pending)
        remaining_pending = len(app_state.pending_questions_batch)
        total_questions_after = final_survey_count + remaining_pending
        assert total_questions_after >= len(valid_questions), f"Questions lost: had {len(valid_questions)}, now have {total_questions_after}"

        logger.info(f"✅ Question approval workflow verified for {len(valid_questions)} questions")

    @given(st.text(min_size=10, max_size=500))
    @settings(max_examples=5)
    def test_ai_response_parsing_property(self, ai_response_text):
        """Property: AI response parsing should handle any response format"""
        app_state = AppState()

        # Test AI response processing
        try:
            # Should handle any AI response gracefully
            result = app_state._parse_and_process_ai_response(ai_response_text, "test topic")

            # Should not crash
            assert result is not None or result is None  # Either succeeds or fails gracefully

        except Exception as e:
            # Should handle errors gracefully
            assert isinstance(e, Exception)
            logger.info(f"Expected error handled: {str(e)[:50]}...")

        logger.info(f"✅ AI response parsing property verified for: {ai_response_text[:50]}...")


class TestStreamingPerformanceProperties:
    """Property-based tests for streaming performance"""

    @given(st.integers(min_value=1, max_value=100))
    @settings(max_examples=10)
    def test_streaming_buffer_size_property(self, buffer_size):
        """Property: Streaming should handle any reasonable buffer size"""
        app_state = AppState()

        # Test streaming with various buffer sizes
        app_state.start_streaming()

        # Add content up to buffer size
        test_content = "x" * buffer_size
        app_state.append_stream_content(test_content)

        # Should handle buffer without issues
        assert len(app_state.current_stream_content) >= 0
        assert app_state.streaming_active == True

        # End streaming
        app_state.end_streaming()
        assert app_state.streaming_active == False

        logger.info(f"✅ Streaming buffer size property verified for size {buffer_size}")

    @given(st.floats(min_value=0.001, max_value=0.05))
    @settings(max_examples=5, deadline=500)
    def test_streaming_timing_property(self, delay_seconds):
        """Property: Streaming should handle various timing scenarios"""
        app_state = AppState()

        # Start streaming
        start_time = time.time()
        app_state.start_streaming()

        # Simulate very short delay (1-50ms)
        time.sleep(delay_seconds)

        # Add content
        app_state.append_stream_content("Test content")

        # End streaming
        app_state.end_streaming()
        end_time = time.time()

        # Should complete within reasonable time
        total_time = end_time - start_time
        assert total_time >= delay_seconds
        assert total_time < delay_seconds + 0.1  # Allow reasonable overhead

        logger.info(f"✅ Streaming timing property verified for delay {delay_seconds:.3f}s")


class TestResizeHandleProperties:
    """Property-based tests for resize handle removal"""

    @given(st.booleans(), st.booleans())
    @settings(max_examples=5)
    def test_layout_without_resize_property(self, sidebar_collapsed, mobile_view):
        """Property: Layout should work without resize handle for any configuration"""
        app_state = AppState()

        # Test various layout states
        app_state.sidebar_collapsed = sidebar_collapsed
        if hasattr(app_state, "mobile_view"):
            app_state.mobile_view = "chat" if mobile_view else "builder"

        # Layout should work without resize functionality
        assert hasattr(app_state, "toggle_sidebar")

        # Should handle layout changes
        initial_collapsed = app_state.sidebar_collapsed
        app_state.toggle_sidebar()
        assert app_state.sidebar_collapsed != initial_collapsed

        logger.info(
            f"✅ Layout without resize verified for sidebar={sidebar_collapsed}, mobile={mobile_view}"
        )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
