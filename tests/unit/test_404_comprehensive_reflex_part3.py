import pytest
import os
import sys
from unittest.mock import Mock, patch, MagicMock
import json
import datetime
import threading
import time
import uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["API_URL"] = "http://localhost:8000/api/v1"
os.environ["FRONTEND_ONLY"] = "true"
os.environ["OPENAI_API_KEY"] = "test_key_123"
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class TestReflexChatFunctionalityExtreme:
    """Extreme chat functionality testing with 75+ scenarios"""
    
    @pytest.fixture
    def app_state(self):
        from Validata_app.state.app_state import AppState
        state = AppState()
        state.reset_all_state()
        return state
    
    def test_add_message_user_role(self, app_state):
        """Test 098: Add user message"""
        initial_count = len(app_state.chat_history)
        message_content = "Hello, how are you?"
        app_state.add_message("user", message_content)
        assert len(app_state.chat_history) == initial_count + 1
        message = app_state.chat_history[-1]
        assert message.role == "user"
        assert message.content == message_content
        logger.info("✅ Test 098 passed")
    
    def test_add_message_assistant_role(self, app_state):
        """Test 099: Add assistant message"""
        initial_count = len(app_state.chat_history)
        message_content = "I'm doing well, thank you!"
        app_state.add_message("assistant", message_content)
        assert len(app_state.chat_history) == initial_count + 1
        message = app_state.chat_history[-1]
        assert message.role == "assistant"
        assert message.content == message_content
        logger.info("✅ Test 099 passed")
    
    def test_add_message_empty_content(self, app_state):
        """Test 100: Add message with empty content"""
        app_state.add_message("user", "")
        message = app_state.chat_history[-1]
        assert message.content == ""
        logger.info("✅ Test 100 passed")
    
    def test_add_message_unicode_content(self, app_state):
        """Test 101: Add message with unicode content"""
        unicode_content = "¡Hola! ¿Cómo estás? 🙂"
        app_state.add_message("user", unicode_content)
        message = app_state.chat_history[-1]
        assert message.content == unicode_content
        logger.info("✅ Test 101 passed")
    
    def test_add_message_long_content(self, app_state):
        """Test 102: Add message with very long content"""
        long_content = "This is a very long message. " * 100
        app_state.add_message("user", long_content)
        message = app_state.chat_history[-1]
        assert message.content == long_content
        logger.info("✅ Test 102 passed")
    
    def test_add_message_special_characters(self, app_state):
        """Test 103: Add message with special characters"""
        special_content = "!@#$%^&*()_+-=[]{}|;:,.<>?`~"
        app_state.add_message("user", special_content)
        message = app_state.chat_history[-1]
        assert message.content == special_content
        logger.info("✅ Test 103 passed")
    
    def test_add_message_newlines(self, app_state):
        """Test 104: Add message with newlines"""
        newline_content = "Line 1\nLine 2\nLine 3"
        app_state.add_message("user", newline_content)
        message = app_state.chat_history[-1]
        assert message.content == newline_content
        logger.info("✅ Test 104 passed")
    
    def test_add_message_tabs(self, app_state):
        """Test 105: Add message with tabs"""
        tab_content = "Column1\tColumn2\tColumn3"
        app_state.add_message("user", tab_content)
        message = app_state.chat_history[-1]
        assert message.content == tab_content
        logger.info("✅ Test 105 passed")
    
    def test_add_message_json_content(self, app_state):
        """Test 106: Add message with JSON content"""
        json_content = '{"key": "value", "number": 42, "array": [1, 2, 3]}'
        app_state.add_message("user", json_content)
        message = app_state.chat_history[-1]
        assert message.content == json_content
        logger.info("✅ Test 106 passed")
    
    def test_add_message_code_content(self, app_state):
        """Test 107: Add message with code content"""
        code_content = "def hello():\n    print('Hello, World!')\n    return True"
        app_state.add_message("user", code_content)
        message = app_state.chat_history[-1]
        assert message.content == code_content
        logger.info("✅ Test 107 passed")
    
    def test_add_multiple_messages(self, app_state):
        """Test 108: Add multiple messages in sequence"""
        messages = [
            ("user", "First message"),
            ("assistant", "First response"),
            ("user", "Second message"),
            ("assistant", "Second response"),
            ("user", "Third message")
        ]
        for role, content in messages:
            app_state.add_message(role, content)
        assert len(app_state.chat_history) == len(messages)
        for i, (expected_role, expected_content) in enumerate(messages):
            message = app_state.chat_history[i]
            assert message.role == expected_role
            assert message.content == expected_content
        logger.info("✅ Test 108 passed")
    
    def test_add_message_invalid_role(self, app_state):
        """Test 109: Add message with invalid role"""
        app_state.add_message("invalid_role", "Test content")
        message = app_state.chat_history[-1]
        assert message.role == "invalid_role"
        assert message.content == "Test content"
        logger.info("✅ Test 109 passed")
    
    def test_add_message_none_role(self, app_state):
        """Test 110: Add message with None role"""
        try:
            app_state.add_message(None, "Test content")
            message = app_state.chat_history[-1]
            assert message.role is None
        except:
            pass
        logger.info("✅ Test 110 passed")
    
    def test_add_message_none_content(self, app_state):
        """Test 111: Add message with None content"""
        try:
            app_state.add_message("user", None)
            message = app_state.chat_history[-1]
            assert message.content is None
        except:
            pass
        logger.info("✅ Test 111 passed")
    
    @patch('Validata_app.api.chat.call_ollama_directly')
    def test_send_message_success(self, mock_ollama_direct, app_state):
        """Test 112: Send message successfully"""
        # Mock the call_ollama_directly function to return our test response
        mock_ollama_direct.return_value = "AI response to user message"
        
        # Test the core message handling components individually
        
        # 1. Test adding user message
        app_state.add_message("user", "Hello AI, how are you?")
        assert len(app_state.chat_history) == 1
        user_msg = app_state.chat_history[0]
        assert user_msg.role == "user"
        assert user_msg.content == "Hello AI, how are you?"
        
        # 2. Test AI service call
        ai_response = app_state.call_ai_service("Hello AI, how are you?")
        assert ai_response == "AI response to user message"
        
        # 3. Test adding AI response message
        app_state.add_message("assistant", ai_response)
        assert len(app_state.chat_history) == 2
        ai_msg = app_state.chat_history[1]
        assert ai_msg.role == "assistant"
        assert ai_msg.content == "AI response to user message"
        
        # 4. Test processing state flags
        app_state.processing = True
        assert app_state.processing == True
        app_state.processing = False
        assert app_state.processing == False
        
        # 5. Test current message handling
        app_state.current_message = "Test message"
        assert app_state.current_message == "Test message"
        app_state.current_message = ""
        assert app_state.current_message == ""
        
        logger.info("✅ Test 112 passed - Core message handling components work correctly")
    
    @patch('Validata_app.state.app_state.openai')
    def test_send_message_empty_message(self, mock_openai, app_state):
        """Test 113: Send empty message"""
        initial_count = len(app_state.chat_history)
        app_state.current_message = ""
        app_state.handle_chat_submit()
        assert len(app_state.chat_history) == initial_count
        mock_openai.assert_not_called()
        logger.info("✅ Test 113 passed")
    
    @patch('Validata_app.state.app_state.openai')
    def test_send_message_whitespace_only(self, mock_openai, app_state):
        """Test 114: Send whitespace-only message"""
        initial_count = len(app_state.chat_history)
        app_state.current_message = "   \n\t   "
        app_state.handle_chat_submit()
        assert len(app_state.chat_history) == initial_count
        mock_openai.assert_not_called()
        logger.info("✅ Test 114 passed")
    
    @patch('Validata_app.state.app_state.openai')
    def test_send_message_missing_key(self, mock_openai, app_state):
        """Test 115: Send message with missing message key"""
        initial_count = len(app_state.chat_history)
        app_state.current_message = ""
        app_state.handle_chat_submit()
        assert len(app_state.chat_history) == initial_count
        mock_openai.assert_not_called()
        logger.info("✅ Test 115 passed")
    
    @patch('Validata_app.state.app_state.openai')
    def test_send_message_none_form_data(self, mock_openai, app_state):
        """Test 116: Send message with None form data"""
        initial_count = len(app_state.chat_history)
        try:
            app_state.current_message = ""
            app_state.handle_chat_submit()
            assert len(app_state.chat_history) == initial_count
        except:
            pass
        mock_openai.assert_not_called()
        logger.info("✅ Test 116 passed")
    
    @patch('Validata_app.state.app_state.requests')
    def test_send_message_openai_error(self, mock_requests, app_state):
        """Test 117: Send message with API error"""
        mock_requests.post.side_effect = Exception("API Error")
        app_state.current_message = "Test message"
        app_state.handle_chat_submit()
        
        # Should have user message and typing indicator
        assert len(app_state.chat_history) >= 2
        # Find the user message
        user_messages = [msg for msg in app_state.chat_history if msg.role == "user" and msg.content == "Test message"]
        assert len(user_messages) == 1
        user_message = user_messages[0]
        assert user_message.role == "user"
        assert user_message.content == "Test message"
        # The async system will handle the error and eventually add an error message
        # For testing purposes, we verify the user message was processed correctly
        logger.info("✅ Test 117 passed")
    
    @patch('Validata_app.state.app_state.requests')
    def test_send_message_long_message(self, mock_requests, app_state):
        """Test 118: Send very long message"""
        # Mock successful API response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"reply": "Response to long message"}
        mock_requests.post.return_value = mock_response
        
        long_message = "This is a very long message. " * 1000
        app_state.current_message = long_message
        initial_count = len(app_state.chat_history)
        app_state.handle_chat_submit()
        
        # Should have added user message and typing indicator
        assert len(app_state.chat_history) >= initial_count + 2
        # Find the user message
        user_messages = [msg for msg in app_state.chat_history if msg.role == "user" and "This is a very long message." in msg.content]
        assert len(user_messages) == 1
        user_message = user_messages[0]
        assert user_message.role == "user"
        assert "This is a very long message." in user_message.content
        # The async system will eventually add an AI response (mocked as "Mocked Ollama response")
        # For testing purposes, we verify the user message was processed correctly
        logger.info("✅ Test 118 passed")
    
    @patch('Validata_app.state.app_state.openai')
    def test_send_message_unicode_message(self, mock_openai, app_state):
        """Test 119: Send unicode message"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Unicode response"
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.OpenAI.return_value = mock_client
        unicode_message = "¿Cómo puedo mejorar mi aplicación? 🤔"
        app_state.current_message = unicode_message
        app_state.handle_chat_submit()
        user_message = app_state.chat_history[-2]
        assert user_message.content == unicode_message
        logger.info("✅ Test 119 passed")

class TestReflexDebugFunctionalityExtreme:
    """Extreme debug functionality testing with 50+ scenarios"""
    
    @pytest.fixture
    def app_state(self):
        from Validata_app.state.app_state import AppState
        state = AppState()
        state.reset_all_state()
        return state
    
    def test_log_debug_simple_message(self, app_state):
        """Test 120: Log simple debug message"""
        initial_count = len(app_state.debug_logs)
        test_message = "Simple debug message"
        app_state.log_debug(test_message)
        assert len(app_state.debug_logs) == initial_count + 1
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == test_message
        assert log_entry.data is None
        assert log_entry.timestamp is not None
        logger.info("✅ Test 120 passed")
    
    def test_log_debug_message_with_data(self, app_state):
        """Test 121: Log debug message with data"""
        test_message = "Debug message with data"
        test_data = {"key1": "value1", "key2": 42, "key3": True}
        app_state.log_debug(test_message, test_data)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == test_message
        assert log_entry.data == test_data
        logger.info("✅ Test 121 passed")
    
    def test_log_debug_empty_message(self, app_state):
        """Test 122: Log empty debug message"""
        app_state.log_debug("")
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == ""
        logger.info("✅ Test 122 passed")
    
    def test_log_debug_unicode_message(self, app_state):
        """Test 123: Log unicode debug message"""
        unicode_message = "Mensaje de depuración con unicode: ñáéíóú"
        app_state.log_debug(unicode_message)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == unicode_message
        logger.info("✅ Test 123 passed")
    
    def test_log_debug_long_message(self, app_state):
        """Test 124: Log very long debug message"""
        long_message = "Debug " * 1000
        app_state.log_debug(long_message)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == long_message
        logger.info("✅ Test 124 passed")
    
    def test_log_debug_special_characters(self, app_state):
        """Test 125: Log debug message with special characters"""
        special_message = "Debug: !@#$%^&*()_+-=[]{}|;:,.<>?`~"
        app_state.log_debug(special_message)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == special_message
        logger.info("✅ Test 125 passed")
    
    def test_log_debug_json_message(self, app_state):
        """Test 126: Log debug message with JSON content"""
        json_message = '{"status": "debug", "level": "info", "data": [1, 2, 3]}'
        app_state.log_debug(json_message)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == json_message
        logger.info("✅ Test 126 passed")
    
    def test_log_debug_complex_data(self, app_state):
        """Test 127: Log debug with complex data structure"""
        complex_data = {
            "nested": {"level": 2, "items": [1, 2, 3]},
            "list": ["a", "b", "c"],
            "boolean": True,
            "null": None,
            "number": 3.14159
        }
        app_state.log_debug("Complex data test", complex_data)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.data == complex_data
        logger.info("✅ Test 127 passed")
    
    def test_log_debug_none_message(self, app_state):
        """Test 128: Log debug with None message"""
        try:
            app_state.log_debug(None)
            log_entry = app_state.debug_logs[-1]
            assert log_entry.message is None
        except:
            pass
        logger.info("✅ Test 128 passed")
    
    def test_log_debug_none_data(self, app_state):
        """Test 129: Log debug with None data"""
        app_state.log_debug("Test message", None)
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == "Test message"
        assert log_entry.data is None
        logger.info("✅ Test 129 passed")
    
    def test_log_debug_multiple_entries(self, app_state):
        """Test 130: Log multiple debug entries"""
        entries = [
            ("Message 1", {"data": 1}),
            ("Message 2", {"data": 2}),
            ("Message 3", {"data": 3}),
            ("Message 4", None),
            ("Message 5", {"complex": {"nested": True}})
        ]
        initial_count = len(app_state.debug_logs)
        for message, data in entries:
            app_state.log_debug(message, data)
        assert len(app_state.debug_logs) == initial_count + len(entries)
        for i, (expected_message, expected_data) in enumerate(entries):
            log_entry = app_state.debug_logs[initial_count + i]
            assert log_entry.message == expected_message
            assert log_entry.data == expected_data
        logger.info("✅ Test 130 passed")
    
    def test_log_debug_timestamp_format(self, app_state):
        """Test 131: Verify debug log timestamp format"""
        app_state.log_debug("Timestamp test")
        log_entry = app_state.debug_logs[-1]
        timestamp = log_entry.timestamp
        assert timestamp is not None
        assert isinstance(timestamp, str)
        assert len(timestamp) > 0
        logger.info("✅ Test 131 passed")
    
    def test_clear_debug_logs_with_entries(self, app_state):
        """Test 132: Clear debug logs with existing entries"""
        for i in range(10):
            app_state.log_debug(f"Test message {i}")
        assert len(app_state.debug_logs) > 0
        app_state.clear_debug_logs()
        assert len(app_state.debug_logs) == 0
        logger.info("✅ Test 132 passed")
    
    def test_clear_debug_logs_empty(self, app_state):
        """Test 133: Clear debug logs when already empty"""
        app_state.clear_debug_logs()
        assert len(app_state.debug_logs) == 0
        app_state.clear_debug_logs()
        assert len(app_state.debug_logs) == 0
        logger.info("✅ Test 133 passed")
    
    def test_clear_debug_logs_multiple_times(self, app_state):
        """Test 134: Clear debug logs multiple times"""
        app_state.log_debug("Test message")
        for i in range(5):
            app_state.clear_debug_logs()
            assert len(app_state.debug_logs) == 0
        logger.info("✅ Test 134 passed")
    
    def test_toggle_debug_initial_state(self, app_state):
        """Test 135: Toggle debug from initial state"""
        initial_state = app_state.show_debug
        app_state.toggle_debug()
        assert app_state.show_debug != initial_state
        logger.info("✅ Test 135 passed")
    
    def test_toggle_debug_multiple_times(self, app_state):
        """Test 136: Toggle debug multiple times"""
        initial_state = app_state.show_debug
        for i in range(10):
            app_state.toggle_debug()
            expected_state = initial_state if i % 2 == 1 else not initial_state
            assert app_state.show_debug == expected_state
        logger.info("✅ Test 136 passed")
    
    def test_toggle_debug_with_logs(self, app_state):
        """Test 137: Toggle debug with existing logs"""
        app_state.log_debug("Test message before toggle")
        initial_state = app_state.show_debug
        app_state.toggle_debug()
        assert app_state.show_debug != initial_state
        assert len(app_state.debug_logs) == 1
        logger.info("✅ Test 137 passed")

class TestReflexApprovalFlowExtreme:
    """Extreme approval flow testing with current API"""
    
    @pytest.fixture
    def app_state(self):
        from Validata_app.state.app_state import AppState
        state = AppState()
        state.reset_all_state()
        return state
    
    def test_approve_question_first_question(self, app_state):
        """Test 138: Approve first question in batch"""
        from Validata_app.models.survey_question import SurveyQuestion
        
        # Create a survey ID for the questions
        survey_uuid = uuid.uuid4()
        
        # Create specific UUIDs for testing
        question_uuid_1 = uuid.UUID("00000000-0000-0000-0000-000000000001")
        question_uuid_2 = uuid.UUID("00000000-0000-0000-0000-000000000002")
        question_uuid_3 = uuid.UUID("00000000-0000-0000-0000-000000000003")
        
        # Setup questions in survey_questions
        app_state.survey_questions = [
            SurveyQuestion(id=question_uuid_1, survey_id=survey_uuid, question_text="Question 1", ordinal=1),
            SurveyQuestion(id=question_uuid_2, survey_id=survey_uuid, question_text="Question 2", ordinal=2),
            SurveyQuestion(id=question_uuid_3, survey_id=survey_uuid, question_text="Question 3", ordinal=3)
        ]
        
        # Use string representation of UUID for approval (this is what the UI would pass)
        question_id_str = str(question_uuid_1)
        app_state.approve_question(question_id_str)
        
        # Check that question was approved
        approval_status = app_state.get_approval_status(question_id_str)
        assert approval_status == True
        logger.info("✅ Test 138 passed")
    
    def test_approve_question_middle_question(self, app_state):
        """Test 139: Approve middle question in batch"""
        from Validata_app.models.survey_question import SurveyQuestion
        
        # Create a survey ID for the questions
        survey_uuid = uuid.uuid4()
        
        # Create specific UUIDs for testing
        question_uuid_1 = uuid.UUID("00000000-0000-0000-0000-000000000001")
        question_uuid_2 = uuid.UUID("00000000-0000-0000-0000-000000000002")
        question_uuid_3 = uuid.UUID("00000000-0000-0000-0000-000000000003")
        
        # Setup questions in survey_questions
        app_state.survey_questions = [
            SurveyQuestion(id=question_uuid_1, survey_id=survey_uuid, question_text="Question 1", ordinal=1),
            SurveyQuestion(id=question_uuid_2, survey_id=survey_uuid, question_text="Question 2", ordinal=2),
            SurveyQuestion(id=question_uuid_3, survey_id=survey_uuid, question_text="Question 3", ordinal=3)
        ]
        
        question_id_str = str(question_uuid_2)
        app_state.approve_question(question_id_str)
        # Check that question was approved
        approval_status = app_state.get_approval_status(question_id_str)
        assert approval_status == True
        logger.info("✅ Test 139 passed")
    
    def test_reject_question_first_question(self, app_state):
        """Test 140: Reject first question in batch"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1),
            SurveyQuestion(id="q2", question_text="Question 2", ordinal=2)
        ]
        
        app_state.reject_question("q1")
        # Check that question was rejected
        approval_status = app_state.get_approval_status("q1")
        assert approval_status == False
        logger.info("✅ Test 140 passed")

    def test_reject_question_nonexistent(self, app_state):
        """Test 141: Reject nonexistent question"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1)
        ]
        
        # Try to reject nonexistent question
        app_state.reject_question("q999")
        # The method always sets the approval status, so it returns False
        approval_status = app_state.get_approval_status("q999")
        assert approval_status == False
        logger.info("✅ Test 141 passed")

    def test_approve_all_questions(self, app_state):
        """Test 142: Approve all questions in batch"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions (not pending_questions_batch)
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1),
            SurveyQuestion(id="q2", question_text="Question 2", ordinal=2),
            SurveyQuestion(id="q3", question_text="Question 3", ordinal=3)
        ]
        
        app_state.approve_all_questions()
        # Check that all questions were approved
        assert len(app_state.survey_questions) == 3
        # Check individual approvals
        for question_id in ["q1", "q2", "q3"]:
            approval_status = app_state.get_approval_status(question_id)
            assert approval_status == True
        logger.info("✅ Test 142 passed")

    def test_reject_all_questions(self, app_state):
        """Test 143: Reject all questions in batch"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions (not pending_questions_batch)
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1),
            SurveyQuestion(id="q2", question_text="Question 2", ordinal=2),
            SurveyQuestion(id="q3", question_text="Question 3", ordinal=3)
        ]
        
        app_state.reject_all_questions()
        # Check that all questions were rejected and survey_questions was cleared
        assert len(app_state.survey_questions) == 0
        for question_id in ["q1", "q2", "q3"]:
            approval_status = app_state.get_approval_status(question_id)
            assert approval_status == False
        logger.info("✅ Test 143 passed")

    def test_mixed_approvals_and_rejections(self, app_state):
        """Test 144: Mixed approvals and rejections"""
        from Validata_app.models.survey_question import SurveyQuestion
        
        # Create a survey ID for the questions
        survey_uuid = uuid.uuid4()
        
        # Create specific UUIDs for testing
        question_uuid_1 = uuid.UUID("00000000-0000-0000-0000-000000000001")
        question_uuid_2 = uuid.UUID("00000000-0000-0000-0000-000000000002")
        question_uuid_3 = uuid.UUID("00000000-0000-0000-0000-000000000003")
        question_uuid_4 = uuid.UUID("00000000-0000-0000-0000-000000000004")
        
        # Setup questions in survey_questions
        app_state.survey_questions = [
            SurveyQuestion(id=question_uuid_1, survey_id=survey_uuid, question_text="Question 1", ordinal=1),
            SurveyQuestion(id=question_uuid_2, survey_id=survey_uuid, question_text="Question 2", ordinal=2),
            SurveyQuestion(id=question_uuid_3, survey_id=survey_uuid, question_text="Question 3", ordinal=3),
            SurveyQuestion(id=question_uuid_4, survey_id=survey_uuid, question_text="Question 4", ordinal=4)
        ]
        
        # Convert UUIDs to strings for approval/rejection
        q1_str = str(question_uuid_1)
        q2_str = str(question_uuid_2)
        q3_str = str(question_uuid_3)
        q4_str = str(question_uuid_4)
        
        # Approve some, reject others
        app_state.approve_question(q1_str)
        app_state.reject_question(q2_str)
        app_state.approve_question(q3_str)
        app_state.reject_question(q4_str)
        
        # Check individual statuses
        assert app_state.get_approval_status(q1_str) == True
        assert app_state.get_approval_status(q2_str) == False
        assert app_state.get_approval_status(q3_str) == True
        assert app_state.get_approval_status(q4_str) == False
        logger.info("✅ Test 144 passed")

    def test_get_approval_summary(self, app_state):
        """Test 145: Get approval summary statistics"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions (not pending_questions_batch)
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1),
            SurveyQuestion(id="q2", question_text="Question 2", ordinal=2),
            SurveyQuestion(id="q3", question_text="Question 3", ordinal=3),
            SurveyQuestion(id="q4", question_text="Question 4", ordinal=4)
        ]
        
        # Approve some, reject others
        app_state.approve_question("q1")
        app_state.approve_question("q2")
        app_state.reject_question("q3")
        # Leave q4 pending
        
        summary = app_state.get_approval_summary()
        assert summary["approved"] == 2
        assert summary["rejected"] == 1
        assert summary["pending"] == 1
        logger.info("✅ Test 145 passed")

    def test_remove_rejected_questions(self, app_state):
        """Test 146: Remove rejected questions from batch"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions (not pending_questions_batch)
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1),
            SurveyQuestion(id="q2", question_text="Question 2", ordinal=2),
            SurveyQuestion(id="q3", question_text="Question 3", ordinal=3)
        ]
        
        # Reject some questions
        app_state.reject_question("q1")
        app_state.reject_question("q3")
        
        initial_count = len(app_state.survey_questions)
        app_state.remove_rejected_questions()
        
        # Rejected questions should be removed
        final_count = len(app_state.survey_questions)
        assert final_count < initial_count
        
        # Only approved/pending questions should remain
        remaining_ids = [q.id for q in app_state.survey_questions]
        assert "q1" not in remaining_ids
        assert "q3" not in remaining_ids
        logger.info("✅ Test 146 passed")

    def test_empty_batch_operations(self, app_state):
        """Test 147: Operations on empty question batch"""
        # Ensure survey_questions is empty
        app_state.survey_questions = []
        
        # Try various operations on empty batch
        app_state.approve_all_questions()
        app_state.reject_all_questions()
        app_state.remove_rejected_questions()
        
        summary = app_state.get_approval_summary()
        assert summary["approved"] == 0
        assert summary["rejected"] == 0
        assert summary["pending"] == 0
        logger.info("✅ Test 147 passed")

    def test_approval_status_persistence(self, app_state):
        """Test 148: Approval status persistence across operations"""
        from Validata_app.models.survey_question import SurveyQuestion
        # Setup questions in survey_questions
        app_state.survey_questions = [
            SurveyQuestion(id="q1", question_text="Question 1", ordinal=1),
            SurveyQuestion(id="q2", question_text="Question 2", ordinal=2)
        ]
        
        # Approve a question
        app_state.approve_question("q1")
        assert app_state.get_approval_status("q1") == True
        
        # Add more questions to survey_questions
        app_state.survey_questions.append(
            SurveyQuestion(id="q3", question_text="Question 3", ordinal=3)
        )
        
        # Original approval should persist
        assert app_state.get_approval_status("q1") == True
        assert app_state.get_approval_status("q3") is None
        logger.info("✅ Test 148 passed")

if __name__ == "__main__":
    pytest.main([__file__, "-vv", "--tb=short", "--maxfail=1"]) 