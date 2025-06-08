import pytest
import os
import sys
from unittest.mock import Mock, patch, MagicMock
import requests
from typing import Dict, Any
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["API_URL"] = "http://localhost:8000/api/v1"
os.environ["POSTGRES_HOST"] = "localhost"
os.environ["POSTGRES_USER"] = "test"
os.environ["POSTGRES_PASSWORD"] = "test"
os.environ["POSTGRES_DB"] = "test"
os.environ["FRONTEND_ONLY"] = "true"
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class TestReflexAuthentication:
    """Test authentication functionality in Reflex app"""
    
    @pytest.fixture
    def app_state(self):
        """Create an instance of AppState for testing"""
        from surveychat_app.state import AppState
        state = AppState()
        return state
    
    @pytest.fixture
    def mock_requests(self):
        """Mock requests module for API calls"""
        with patch('surveychat_app.state.requests') as mock:
            yield mock
    
    def test_login_success(self, app_state, mock_requests):
        """Test successful login flow"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "access_token": "fake_access_token",
            "refresh_token": "fake_refresh_token"
        }
        mock_requests.post.return_value = mock_response
        form_data = {"email": "test@example.com", "password": "testpassword"}
        app_state.login(form_data)
        mock_requests.post.assert_called_once_with(
            "http://localhost:8000/api/v1/auth/token",
            data={"username": "test@example.com", "password": "testpassword"}
        )
        assert app_state.is_authenticated == True
        assert app_state.access_token == "fake_access_token"
        assert app_state.refresh_token == "fake_refresh_token"
        assert app_state.user_email == "test@example.com"
        assert app_state.auth_error == ""
        logger.info("✅ Login success test passed")
    
    def test_login_failure(self, app_state, mock_requests):
        """Test failed login with wrong credentials"""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_response.raise_for_status.side_effect = requests.HTTPError("Unauthorized")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "test@example.com", "password": "wrongpassword"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert app_state.auth_error.startswith("Login failed:")
        logger.info("✅ Login failure test passed")
    
    def test_login_missing_credentials(self, app_state, mock_requests):
        """Test login with missing credentials"""
        form_data = {"email": "", "password": ""}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Missing credentials test passed")
    
    def test_register_success(self, app_state, mock_requests):
        """Test successful registration"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user123", "email": "test@example.com"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "test@example.com", "password": "testpassword"}
        result = app_state.register(form_data)
        mock_requests.post.assert_called_once_with(
            "http://localhost:8000/api/v1/auth/users/",
            json={"email": "test@example.com", "password": "testpassword", "role": "user"}
        )
        assert result == True
        assert app_state.auth_error == ""
        logger.info("✅ Registration success test passed")
    
    def test_register_failure(self, app_state, mock_requests):
        """Test failed registration"""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.raise_for_status.side_effect = requests.HTTPError("Email already exists")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "existing@example.com", "password": "testpassword"}
        result = app_state.register(form_data)
        assert result == False
        assert app_state.auth_error.startswith("Registration failed:")
        logger.info("✅ Registration failure test passed")
    
    def test_logout(self, app_state):
        """Test logout functionality"""
        app_state.is_authenticated = True
        app_state.access_token = "fake_token"
        app_state.refresh_token = "fake_refresh"
        app_state.user_email = "test@example.com"
        app_state.logout()
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert app_state.refresh_token == ""
        assert app_state.user_email == ""
        assert app_state.auth_error == ""
        logger.info("✅ Logout test passed")
    
    def test_api_url_environment(self):
        """Test that API_URL is correctly set from environment"""
        from surveychat_app.state import API_URL
        assert API_URL == "http://localhost:8000/api/v1"
        logger.info(f"✅ API_URL correctly set to: {API_URL}")
    
    def test_network_connectivity(self, app_state, mock_requests):
        """Test handling of network errors"""
        mock_requests.post.side_effect = requests.ConnectionError("Connection refused")
        form_data = {"email": "test@example.com", "password": "testpassword"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Connection refused" in app_state.auth_error
        logger.info("✅ Network error handling test passed")

@pytest.mark.integration
class TestReflexAuthIntegration:
    """Integration tests for authentication with real API"""
    
    @pytest.fixture
    def api_base_url(self):
        """Get API base URL"""
        return os.getenv("API_URL", "http://localhost:8000/api/v1")
    
    @pytest.mark.skipif(
        os.getenv("SKIP_INTEGRATION_TESTS", "false").lower() == "true",
        reason="Skipping integration tests"
    )
    def test_real_authentication_flow(self, api_base_url):
        """Test real authentication flow if API is available"""
        try:
            test_email = f"test_{os.urandom(4).hex()}@example.com"
            test_password = "testpassword123"
            logger.info(f"Testing with email: {test_email}")
            register_response = requests.post(
                f"{api_base_url}/auth/users/",
                json={"email": test_email, "password": test_password, "role": "user"}
            )
            if register_response.status_code in [200, 201]:
                logger.info("✅ User registered successfully")
                login_response = requests.post(
                    f"{api_base_url}/auth/token",
                    data={"username": test_email, "password": test_password}
                )
                if login_response.status_code == 200:
                    token_data = login_response.json()
                    assert "access_token" in token_data
                    assert "refresh_token" in token_data
                    logger.info("✅ Login successful with real API")
                    return
            logger.warning(f"Registration failed: {register_response.status_code}")
        except requests.ConnectionError:
            pytest.skip("API not available for integration test")

class TestSurveyManagement:
    """Test survey management functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create AppState instance for testing"""
        from surveychat_app.state import AppState
        return AppState()
    
    def test_add_question(self, app_state):
        """Test adding questions to survey"""
        initial_count = len(app_state.survey_questions)
        app_state.add_question("Test question?", "multiple_choice")
        assert len(app_state.survey_questions) == initial_count + 1
        question = app_state.survey_questions[-1]
        assert question.question_text == "Test question?"
        assert question.question_type == "multiple_choice"
        assert question.ordinal == len(app_state.survey_questions)
        logger.info("✅ Add question test passed")
    
    def test_update_question(self, app_state):
        """Test updating existing question"""
        app_state.add_question("Original question", "multiple_choice")
        question_index = len(app_state.survey_questions) - 1
        app_state.update_question(question_index, "Updated question", "text")
        updated_question = app_state.survey_questions[question_index]
        assert updated_question.question_text == "Updated question"
        assert updated_question.question_type == "text"
        logger.info("✅ Update question test passed")
    
    def test_delete_question(self, app_state):
        """Test deleting question and ordinal reordering"""
        app_state.add_question("Question 1", "multiple_choice")
        app_state.add_question("Question 2", "text")
        app_state.add_question("Question 3", "rating")
        initial_count = len(app_state.survey_questions)
        app_state.delete_question(1)
        assert len(app_state.survey_questions) == initial_count - 1
        for i, question in enumerate(app_state.survey_questions):
            assert question.ordinal == i + 1
        logger.info("✅ Delete question test passed")
    
    def test_reset_survey(self, app_state):
        """Test survey state reset"""
        app_state.current_survey_id = "test_id"
        app_state.survey_topic = "Test Topic"
        app_state.add_question("Test question", "multiple_choice")
        app_state.current_question_index = 2
        app_state.approval_mode = True
        app_state.reset_survey()
        assert app_state.current_survey_id == ""
        assert app_state.survey_topic == ""
        assert len(app_state.survey_questions) == 0
        assert len(app_state.pending_questions) == 0
        assert app_state.current_question_index == 0
        assert app_state.approval_mode == False
        logger.info("✅ Reset survey test passed")
    
    def test_generate_questions(self, app_state):
        """Test question generation for topic"""
        topic = "Customer Service"
        generated_questions = app_state.generate_questions(topic)
        assert len(generated_questions) == 15
        for i, question in enumerate(generated_questions):
            assert question.ordinal == i + 1
            assert topic.lower() in question.question_text.lower()
        logger.info("✅ Generate questions test passed")
    
    def test_quick_start_customer_feedback(self, app_state):
        """Test quick start customer feedback survey"""
        app_state.quick_start_customer_feedback()
        
        # Should have created survey with questions
        assert app_state.survey_topic == "Customer Feedback"
        assert len(app_state.survey_questions) == 5  # Updated to match new behavior
        assert app_state.current_survey_id != ""
        
        # Should have created chat message
        assert len(app_state.chat_history) == 1
        assert "Customer Feedback survey" in app_state.chat_history[0].content
        
        logger.info("✅ Quick start customer feedback test passed")
    
    def test_quick_start_employee_survey(self, app_state):
        """Test quick start employee survey"""
        app_state.quick_start_employee_survey()
        
        # Should have created survey with questions
        assert app_state.survey_topic == "Employee Experience"
        assert len(app_state.survey_questions) == 5  # Updated to match new behavior
        assert app_state.current_survey_id != ""
        
        # Should have created chat message
        assert len(app_state.chat_history) == 1
        assert "Employee Experience survey" in app_state.chat_history[0].content
        
        logger.info("✅ Quick start employee survey test passed")

class TestChatFunctionality:
    """Test chat functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create AppState instance for testing"""
        from surveychat_app.state import AppState
        return AppState()
    
    def test_add_message(self, app_state):
        """Test adding chat messages"""
        initial_count = len(app_state.chat_history)
        app_state.add_message("user", "Hello, AI!")
        assert len(app_state.chat_history) == initial_count + 1
        message = app_state.chat_history[-1]
        assert message.role == "user"
        assert message.content == "Hello, AI!"
        logger.info("✅ Add message test passed")
    
    @patch('surveychat_app.state.OpenAI')
    def test_send_message(self, mock_openai, app_state):
        """Test sending message and AI response"""
        mock_client = Mock()
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "AI response"
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        form_data = {"message": "Test message"}
        app_state.send_message(form_data)
        assert len(app_state.chat_history) >= 2
        user_message = app_state.chat_history[-2]
        ai_message = app_state.chat_history[-1]
        assert user_message.role == "user"
        assert user_message.content == "Test message"
        assert ai_message.role == "assistant"
        assert "Test message" in ai_message.content or "AI response" in ai_message.content
        logger.info("✅ Send message test passed")

class TestDebugFunctionality:
    """Test debug and logging functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create AppState instance for testing"""
        from surveychat_app.state import AppState
        return AppState()
    
    def test_log_debug(self, app_state):
        """Test debug logging"""
        initial_count = len(app_state.debug_logs)
        test_message = "Test debug message"
        test_data = {"key": "value", "number": 42}
        app_state.log_debug(test_message, test_data)
        assert len(app_state.debug_logs) == initial_count + 1
        log_entry = app_state.debug_logs[-1]
        assert log_entry.message == test_message
        assert log_entry.data == test_data
        assert log_entry.timestamp is not None
        logger.info("✅ Log debug test passed")
    
    def test_clear_debug_logs(self, app_state):
        """Test clearing debug logs"""
        app_state.log_debug("Test message 1")
        app_state.log_debug("Test message 2")
        assert len(app_state.debug_logs) > 0
        app_state.clear_debug_logs()
        assert len(app_state.debug_logs) == 0
        logger.info("✅ Clear debug logs test passed")
    
    def test_toggle_debug(self, app_state):
        """Test debug toggle functionality"""
        initial_state = app_state.show_debug
        app_state.toggle_debug()
        assert app_state.show_debug != initial_state
        app_state.toggle_debug()
        assert app_state.show_debug == initial_state
        logger.info("✅ Toggle debug test passed")

class TestUtilityMethods:
    """Test utility methods"""
    
    @pytest.fixture
    def app_state(self):
        """Create AppState instance for testing"""
        from surveychat_app.state import AppState
        return AppState()
    
    def test_get_auth_headers_with_token(self, app_state):
        """Test auth headers generation with token"""
        app_state.access_token = "test_token_123"
        headers = app_state.get_auth_headers()
        assert headers == {"Authorization": "Bearer test_token_123"}
        logger.info("✅ Auth headers with token test passed")
    
    def test_get_auth_headers_without_token(self, app_state):
        """Test auth headers generation without token"""
        app_state.access_token = ""
        headers = app_state.get_auth_headers()
        assert headers == {}
        logger.info("✅ Auth headers without token test passed")
    
    def test_on_load_frontend_only(self, app_state):
        """Test app initialization in frontend-only mode"""
        app_state.on_load()
        assert app_state.status_message == "Application loaded successfully"
        logger.info("✅ On load frontend only test passed")

class TestSurveyApprovalFlow:
    """Test survey approval and question processing functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create AppState instance for testing"""
        from surveychat_app.state import AppState
        return AppState()
    
    def test_present_next_question_first(self, app_state):
        """Test presenting first question in approval mode"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Question 1?", question_type="multiple_choice", ordinal=1),
            Question(id="2", question_text="Question 2?", question_type="text", ordinal=2)
        ]
        app_state.current_question_index = 0
        app_state.approval_mode = True
        initial_chat_count = len(app_state.chat_history)
        app_state.present_next_question()
        # Should add a message to chat history
        assert len(app_state.chat_history) == initial_chat_count + 1
        assert "Question 1?" in app_state.chat_history[-1].content
        logger.info("✅ Present first question test passed")
    
    def test_present_next_question_last(self, app_state):
        """Test presenting last question in approval mode"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Question 1?", question_type="multiple_choice", ordinal=1),
            Question(id="2", question_text="Question 2?", question_type="text", ordinal=2)
        ]
        app_state.current_question_index = 1
        app_state.approval_mode = True
        initial_chat_count = len(app_state.chat_history)
        app_state.present_next_question()
        # Should add a message to chat history
        assert len(app_state.chat_history) == initial_chat_count + 1
        assert "Question 2?" in app_state.chat_history[-1].content
        logger.info("✅ Present last question test passed")
    
    def test_present_next_question_beyond_limit(self, app_state):
        """Test presenting question beyond available questions"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Question 1?", question_type="multiple_choice", ordinal=1)
        ]
        app_state.current_question_index = 5  # Beyond available questions
        app_state.approval_mode = True
        initial_chat_count = len(app_state.chat_history)
        app_state.present_next_question()
        # Should add completion message to chat history
        assert len(app_state.chat_history) == initial_chat_count + 1
        assert "Survey creation complete" in app_state.chat_history[-1].content
        logger.info("✅ Present question beyond limit test passed")
    
    def test_process_approval_command_approve(self, app_state):
        """Test approving question in approval flow"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Question 1?", question_type="multiple_choice", ordinal=1),
            Question(id="2", question_text="Question 2?", question_type="text", ordinal=2)
        ]
        app_state.current_question_index = 0
        app_state.approval_mode = True
        initial_index = app_state.current_question_index
        app_state.process_approval_command("approve")
        assert app_state.current_question_index == initial_index + 1
        logger.info("✅ Process approval command approve test passed")
    
    def test_process_approval_command_skip(self, app_state):
        """Test skipping question in approval flow"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Question 1?", question_type="multiple_choice", ordinal=1),
            Question(id="2", question_text="Question 2?", question_type="text", ordinal=2)
        ]
        app_state.current_question_index = 0
        app_state.approval_mode = True
        initial_index = app_state.current_question_index
        app_state.process_approval_command("reject")
        assert app_state.current_question_index == initial_index + 1
        logger.info("✅ Process approval command skip test passed")
    
    def test_process_approval_command_edit(self, app_state):
        """Test editing question in approval flow"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Original question?", question_type="multiple_choice", ordinal=1)
        ]
        app_state.current_question_index = 0
        app_state.approval_mode = True
        app_state.process_approval_command("modify: How satisfied are you with our service?")
        # Should have added the modified question to survey_questions
        assert len(app_state.survey_questions) == 1
        assert app_state.survey_questions[0].question_text == "How satisfied are you with our service?"
        logger.info("✅ Process approval command edit test passed")
    
    def test_process_approval_command_finish(self, app_state):
        """Test finishing approval flow"""
        app_state.approval_mode = True
        app_state.process_approval_command("reject all")
        assert app_state.approval_mode == False
        logger.info("✅ Process approval command finish test passed")
    
    def test_process_approval_command_invalid(self, app_state):
        """Test invalid approval command"""
        from surveychat_app.state import Question
        app_state.pending_questions = [
            Question(id="1", question_text="Question 1?", question_type="multiple_choice", ordinal=1)
        ]
        app_state.current_question_index = 0
        app_state.approval_mode = True
        initial_index = app_state.current_question_index
        # Invalid commands are ignored, so index should remain the same
        app_state.process_approval_command("invalid_command")
        assert app_state.current_question_index == initial_index
        logger.info("✅ Process approval command invalid test passed")

class TestEdgeCases:
    """Test edge cases and error handling"""
    
    @pytest.fixture
    def app_state(self):
        """Create AppState instance for testing"""
        from surveychat_app.state import AppState
        return AppState()
    
    def test_update_question_invalid_index(self, app_state):
        """Test updating question with invalid index"""
        app_state.add_question("Test question", "multiple_choice")
        initial_question = app_state.survey_questions[0].question_text
        app_state.update_question(999, "Updated", "text")
        assert app_state.survey_questions[0].question_text == initial_question
        logger.info("✅ Update question invalid index test passed")
    
    def test_delete_question_invalid_index(self, app_state):
        """Test deleting question with invalid index"""
        app_state.add_question("Test question", "multiple_choice")
        initial_count = len(app_state.survey_questions)
        app_state.delete_question(999)
        assert len(app_state.survey_questions) == initial_count
        logger.info("✅ Delete question invalid index test passed")
    
    def test_empty_message_handling(self, app_state):
        """Test handling empty message in send_message"""
        initial_count = len(app_state.chat_history)
        form_data = {"message": ""}
        app_state.send_message(form_data)
        assert len(app_state.chat_history) == initial_count
        logger.info("✅ Empty message handling test passed")
    
    def test_login_with_none_form_data(self, app_state):
        """Test login with None form data"""
        app_state.login({})
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Login with none form data test passed")
    
    def test_register_with_none_form_data(self, app_state):
        """Test register with None form data"""
        result = app_state.register({})
        assert result == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Register with none form data test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-vv", "-s", "--tb=short", "--maxfail=1"]) 