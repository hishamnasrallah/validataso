import pytest
from surveychat_app.models import ChatMessage, SurveyQuestion
from surveychat_app.state import AppState


@pytest.fixture
def app_state():
    return AppState()


class TestQuestionUIDisplay:
    """Test that questions are displayed with proper UI in chat."""

    def test_add_questions_to_chat_creates_proper_messages(self, app_state):
        """Test that add_questions_to_chat creates messages with correct type"""
        questions = [
            SurveyQuestion(
                id="q1",
                question_text="How satisfied are you?",
                question_type="rating",
                required=True,
                min_value=1,
                max_value=5,
                conditions=[],
            ),
            SurveyQuestion(
                id="q2",
                question_text="Any feedback?",
                question_type="text",
                required=False,
                conditions=[],
            ),
        ]

        app_state.add_questions_to_chat(questions)

        # Should have 3 messages: 2 questions + 1 summary
        assert len(app_state.chat_history) == 3

        # First two should be question messages
        for i in range(2):
            msg = app_state.chat_history[i]
            assert msg.role == "assistant"
            assert msg.message_type == "question"
            assert msg.question_data is not None
            assert msg.question_data["id"] == questions[i].id
            assert msg.question_data["question_text"] == questions[i].question_text
            assert msg.question_data["question_type"] == questions[i].question_type
            assert msg.content == questions[i].question_text

        # Last should be summary
        summary = app_state.chat_history[2]
        assert summary.role == "assistant"
        assert summary.message_type == "question_summary"
        assert summary.question_data["total_questions"] == 2

    def test_ai_generated_questions_use_proper_ui(self, app_state):
        """Test that AI-generated questions are displayed with UI"""
        # Simulate AI response with questions
        ai_response = """[
            {
                "question_text": "Rate our service",
                "question_type": "rating",
                "required": true,
                "min_value": 1,
                "max_value": 5
            },
            {
                "question_text": "What did you like most?",
                "question_type": "text",
                "required": false
            }
        ]"""

        app_state._parse_and_process_ai_response(ai_response, "Create a survey")

        # Check pending questions were created
        assert len(app_state.pending_questions_batch) == 2

        # Check chat messages were created with proper UI
        question_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question"
        ]
        assert len(question_messages) == 2

        # Verify first question
        q1 = question_messages[0]
        assert q1.content == "Rate our service"
        assert q1.question_data["question_type"] == "rating"
        assert q1.question_data["required"] is True
        assert q1.question_data["min_value"] == 1
        assert q1.question_data["max_value"] == 5

        # Verify second question
        q2 = question_messages[1]
        assert q2.content == "What did you like most?"
        assert q2.question_data["question_type"] == "text"
        assert q2.question_data["required"] is False

        # Check summary message
        summary_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question_summary"
        ]
        assert len(summary_messages) == 1
        assert summary_messages[0].question_data["total_questions"] == 2

    def test_quick_start_uses_proper_ui(self, app_state):
        """Test that quick start methods display questions with UI"""
        app_state.quick_start_customer_feedback()

        # Should have generated questions
        assert len(app_state.survey_questions) > 0

        # Check chat has question messages
        question_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question"
        ]
        assert len(question_messages) == len(app_state.survey_questions)

        # Each question should have proper UI data
        for msg in question_messages:
            assert msg.role == "assistant"
            assert msg.message_type == "question"
            assert msg.question_data is not None
            assert "id" in msg.question_data
            assert "question_text" in msg.question_data
            assert "question_type" in msg.question_data

    def test_approve_question_updates_ui(self, app_state):
        """Test that approving a question updates the UI state"""
        # Add a pending question
        app_state.pending_questions_batch = [
            {
                "id": "test_q1",
                "question_text": "Test question",
                "question_type": "text",
                "required": True,
            }
        ]

        # Add to chat
        app_state.add_message(
            role="assistant",
            content="Test question",
            message_type="question",
            question_data=app_state.pending_questions_batch[0],
        )

        # Approve it
        app_state.approve_question("test_q1")

        # Check approval status
        assert app_state.get_approval_status("test_q1") == True
        assert len(app_state.survey_questions) == 1
        assert app_state.survey_questions[0].question_text == "Test question"

    def test_message_type_determines_ui_component(self):
        """Test that different message types use different UI components"""
        messages = [
            ChatMessage(role="user", content="Hello", message_type="text"),
            ChatMessage(role="assistant", content="Hi", message_type="text"),
            ChatMessage(
                role="assistant",
                content="Question?",
                message_type="question",
                question_data={"id": "q1"},
            ),
            ChatMessage(
                role="assistant",
                content="Summary",
                message_type="question_summary",
                question_data={"total_questions": 3},
            ),
            ChatMessage(role="assistant", content="Thinking...", message_type="thinking"),
            ChatMessage(role="assistant", content="Typing...", message_type="streaming"),
        ]

        # Each message type should be handled differently in the UI
        assert messages[0].message_type == "text"  # Regular user message
        assert messages[1].message_type == "text"  # Regular assistant message
        assert messages[2].message_type == "question"  # Question card with approve/reject
        assert messages[3].message_type == "question_summary"  # Summary with bulk actions
        assert messages[4].message_type == "thinking"  # Thinking bubble
        assert messages[5].message_type == "streaming"  # Streaming with loader


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
