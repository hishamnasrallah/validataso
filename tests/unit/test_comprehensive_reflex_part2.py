import pytest
import os
import sys
from unittest.mock import Mock, patch, MagicMock
import uuid
import json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["API_URL"] = "http://localhost:8000/api/v1"
os.environ["FRONTEND_ONLY"] = "true"
os.environ["OPENAI_API_KEY"] = "test_key_123"
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class TestReflexSurveyManagementExtreme:
    """Extreme survey management testing with 100+ scenarios"""
    
    @pytest.fixture
    def app_state(self):
        from Validata_app.state.app_state import AppState
        state = AppState()
        state.reset_all_state()
        return state
    
    def test_add_question_default_values(self, app_state):
        """Test 047: Add question with default values"""
        initial_count = len(app_state.survey_questions)
        app_state.add_question()
        assert len(app_state.survey_questions) == initial_count + 1
        question = app_state.survey_questions[-1]
        assert question.question_text == "New question..."
        assert question.question_type == "multiple_choice"
        assert question.ordinal == 1
        assert question.id is not None
        logger.info("✅ Test 047 passed")
    
    def test_add_question_custom_values(self, app_state):
        """Test 048: Add question with custom values"""
        custom_text = "How satisfied are you with our service?"
        custom_type = "rating"
        app_state.add_question(custom_text, custom_type)
        question = app_state.survey_questions[-1]
        assert question.question_text == custom_text
        assert question.question_type == custom_type
        assert question.ordinal == 1
        logger.info("✅ Test 048 passed")
    
    def test_add_multiple_questions_ordinal_sequence(self, app_state):
        """Test 049: Add multiple questions with correct ordinal sequence"""
        question_count = 10
        for i in range(question_count):
            app_state.add_question(f"Question {i+1}?", "multiple_choice")
        assert len(app_state.survey_questions) == question_count
        for i, question in enumerate(app_state.survey_questions):
            assert question.ordinal == i + 1
            assert question.question_text == f"Question {i+1}?"
        logger.info("✅ Test 049 passed")
    
    def test_add_question_unicode_text(self, app_state):
        """Test 050: Add question with unicode text"""
        unicode_text = "¿Qué tan satisfecho estás con nuestro servicio?"
        app_state.add_question(unicode_text, "rating")
        question = app_state.survey_questions[-1]
        assert question.question_text == unicode_text
        logger.info("✅ Test 050 passed")
    
    def test_add_question_empty_text(self, app_state):
        """Test 051: Add question with empty text"""
        app_state.add_question("", "text")
        question = app_state.survey_questions[-1]
        assert question.question_text == ""
        assert question.question_type == "text"
        logger.info("✅ Test 051 passed")
    
    def test_add_question_long_text(self, app_state):
        """Test 052: Add question with very long text"""
        long_text = "Q" * 1000
        app_state.add_question(long_text, "text")
        question = app_state.survey_questions[-1]
        assert question.question_text == long_text
        logger.info("✅ Test 052 passed")
    
    def test_add_question_special_characters(self, app_state):
        """Test 053: Add question with special characters"""
        special_texts = [
            "Rate our service (1-10)?",
            "What's your favorite feature?",
            "How much $ would you pay?",
            "Rate us: ★★★★★",
            "Email us @ support@company.com"
        ]
        for i, text in enumerate(special_texts):
            app_state.add_question(text, f"type_{i}")
            question = app_state.survey_questions[-1]
            assert question.question_text == text
        logger.info("✅ Test 053 passed")
    
    def test_add_question_all_types(self, app_state):
        """Test 054: Add questions with all supported types"""
        question_types = [
            "multiple_choice", "text", "rating", "boolean", "number",
            "date", "time", "datetime", "email", "url", "phone",
            "textarea", "select", "checkbox", "radio"
        ]
        for i, qtype in enumerate(question_types):
            app_state.add_question(f"Question for {qtype}?", qtype)
            question = app_state.survey_questions[-1]
            assert question.question_type == qtype
        logger.info("✅ Test 054 passed")
    
    def test_update_question_valid_index(self, app_state):
        """Test 055: Update question with valid index"""
        app_state.add_question("Original question", "multiple_choice")
        question_index = 0
        new_text = "Updated question text"
        new_type = "rating"
        app_state.update_question(question_index, new_text, new_type)
        updated_question = app_state.survey_questions[question_index]
        assert updated_question.question_text == new_text
        assert updated_question.question_type == new_type
        logger.info("✅ Test 055 passed")
    
    def test_update_question_negative_index(self, app_state):
        """Test 056: Update question with negative index"""
        app_state.add_question("Original question", "multiple_choice")
        original_text = app_state.survey_questions[0].question_text
        app_state.update_question(-1, "Updated text", "rating")
        assert app_state.survey_questions[0].question_text == original_text
        logger.info("✅ Test 056 passed")
    
    def test_update_question_index_too_large(self, app_state):
        """Test 057: Update question with index too large"""
        app_state.add_question("Original question", "multiple_choice")
        original_text = app_state.survey_questions[0].question_text
        app_state.update_question(999, "Updated text", "rating")
        assert app_state.survey_questions[0].question_text == original_text
        logger.info("✅ Test 057 passed")
    
    def test_update_question_empty_list(self, app_state):
        """Test 058: Update question when list is empty"""
        app_state.update_question(0, "Updated text", "rating")
        assert len(app_state.survey_questions) == 0
        logger.info("✅ Test 058 passed")
    
    def test_update_question_multiple_questions(self, app_state):
        """Test 059: Update multiple questions"""
        question_count = 5
        for i in range(question_count):
            app_state.add_question(f"Question {i+1}", "multiple_choice")
        for i in range(question_count):
            app_state.update_question(i, f"Updated Question {i+1}", "rating")
        for i in range(question_count):
            question = app_state.survey_questions[i]
            assert question.question_text == f"Updated Question {i+1}"
            assert question.question_type == "rating"
        logger.info("✅ Test 059 passed")
    
    def test_update_question_unicode_text(self, app_state):
        """Test 060: Update question with unicode text"""
        app_state.add_question("Original", "text")
        unicode_text = "¿Cómo estás hoy?"
        app_state.update_question(0, unicode_text, "rating")
        assert app_state.survey_questions[0].question_text == unicode_text
        logger.info("✅ Test 060 passed")
    
    def test_delete_question_valid_index(self, app_state):
        """Test 061: Delete question with valid index"""
        app_state.add_question("Question 1", "text")
        app_state.add_question("Question 2", "rating")
        app_state.add_question("Question 3", "boolean")
        initial_count = len(app_state.survey_questions)
        app_state.delete_question(1)
        assert len(app_state.survey_questions) == initial_count - 1
        assert app_state.survey_questions[0].question_text == "Question 1"
        assert app_state.survey_questions[1].question_text == "Question 3"
        for i, question in enumerate(app_state.survey_questions):
            assert question.ordinal == i + 1
        logger.info("✅ Test 061 passed")
    
    def test_delete_question_first_question(self, app_state):
        """Test 062: Delete first question"""
        app_state.add_question("First", "text")
        app_state.add_question("Second", "text")
        app_state.add_question("Third", "text")
        app_state.delete_question(0)
        assert len(app_state.survey_questions) == 2
        assert app_state.survey_questions[0].question_text == "Second"
        assert app_state.survey_questions[0].ordinal == 1
        assert app_state.survey_questions[1].ordinal == 2
        logger.info("✅ Test 062 passed")
    
    def test_delete_question_last_question(self, app_state):
        """Test 063: Delete last question"""
        app_state.add_question("First", "text")
        app_state.add_question("Second", "text")
        app_state.add_question("Third", "text")
        app_state.delete_question(2)
        assert len(app_state.survey_questions) == 2
        assert app_state.survey_questions[1].question_text == "Second"
        logger.info("✅ Test 063 passed")
    
    def test_delete_question_only_question(self, app_state):
        """Test 064: Delete only question"""
        app_state.add_question("Only question", "text")
        app_state.delete_question(0)
        assert len(app_state.survey_questions) == 0
        logger.info("✅ Test 064 passed")
    
    def test_delete_question_negative_index(self, app_state):
        """Test 065: Delete question with negative index"""
        app_state.add_question("Question", "text")
        initial_count = len(app_state.survey_questions)
        app_state.delete_question(-1)
        assert len(app_state.survey_questions) == initial_count
        logger.info("✅ Test 065 passed")
    
    def test_delete_question_index_too_large(self, app_state):
        """Test 066: Delete question with index too large"""
        app_state.add_question("Question", "text")
        initial_count = len(app_state.survey_questions)
        app_state.delete_question(999)
        assert len(app_state.survey_questions) == initial_count
        logger.info("✅ Test 066 passed")
    
    def test_delete_question_empty_list(self, app_state):
        """Test 067: Delete question from empty list"""
        app_state.delete_question(0)
        assert len(app_state.survey_questions) == 0
        logger.info("✅ Test 067 passed")
    
    def test_delete_all_questions_sequentially(self, app_state):
        """Test 068: Delete all questions sequentially"""
        question_count = 5
        for i in range(question_count):
            app_state.add_question(f"Question {i+1}", "text")
        while len(app_state.survey_questions) > 0:
            app_state.delete_question(0)
        assert len(app_state.survey_questions) == 0
        logger.info("✅ Test 068 passed")
    
    def test_reset_survey_with_data(self, app_state):
        """Test 069: Reset survey with existing data"""
        app_state.current_survey_id = "survey_123"
        app_state.survey_topic = "Customer Satisfaction"
        app_state.add_question("Question 1", "text")
        app_state.add_question("Question 2", "rating")
        app_state.current_question_index = 1
        app_state.reset_survey()
        assert app_state.current_survey_id == ""
        assert app_state.survey_topic == ""
        assert len(app_state.survey_questions) == 0
        assert len(app_state.pending_questions_batch) == 0
        assert app_state.current_question_index == 0
        logger.info("✅ Test 069 passed")
    
    def test_reset_survey_empty_state(self, app_state):
        """Test 070: Reset survey with empty state"""
        app_state.reset_survey()
        assert app_state.current_survey_id == ""
        assert app_state.survey_topic == ""
        assert len(app_state.survey_questions) == 0
        assert len(app_state.pending_questions_batch) == 0
        assert app_state.current_question_index == 0
        logger.info("✅ Test 070 passed")
    
    def test_reset_survey_multiple_times(self, app_state):
        """Test 071: Reset survey multiple times"""
        for iteration in range(3):
            app_state.current_survey_id = f"survey_{iteration}"
            app_state.survey_topic = f"Topic {iteration}"
            app_state.add_question(f"Question {iteration}", "text")
            app_state.reset_survey()
            assert app_state.current_survey_id == ""
            assert app_state.survey_topic == ""
            assert len(app_state.survey_questions) == 0
        logger.info("✅ Test 071 passed")
    
    def test_generate_questions_standard_topic(self, app_state):
        """Test 072: Generate questions for standard topic"""
        topic = "Customer Service"
        generated_questions = app_state.generate_questions(topic)
        # With mocked AI response, fallback generates 3 questions
        assert len(generated_questions) == 3
        for i, question in enumerate(generated_questions):
            assert question.ordinal == i + 1
            assert question.id is not None
            assert topic in question.question_text or topic.lower() in question.question_text.lower()
        logger.info("✅ Test 072 passed")
    
    def test_generate_questions_empty_topic(self, app_state):
        """Test 073: Generate questions for empty topic"""
        topic = ""
        # Empty topic should raise an exception
        with pytest.raises(Exception, match="Topic is required to generate questions"):
            app_state.generate_questions(topic)
        logger.info("✅ Test 073 passed")
    
    def test_generate_questions_unicode_topic(self, app_state):
        """Test 074: Generate questions for unicode topic"""
        topic = "Atención al Cliente"
        generated_questions = app_state.generate_questions(topic)
        # With mocked AI response, fallback generates 3 questions
        assert len(generated_questions) == 3
        for question in generated_questions:
            assert topic in question.question_text or topic.lower() in question.question_text.lower()
        logger.info("✅ Test 074 passed")
    
    def test_generate_questions_long_topic(self, app_state):
        """Test 075: Generate questions for very long topic"""
        topic = "Customer Service and Support Experience Management System"
        generated_questions = app_state.generate_questions(topic)
        # With mocked AI response, fallback generates 3 questions
        assert len(generated_questions) == 3
        for question in generated_questions:
            assert len(question.question_text) > 0
        logger.info("✅ Test 075 passed")
    
    def test_generate_questions_special_characters_topic(self, app_state):
        """Test 076: Generate questions for topic with special characters"""
        topic = "Product & Service Quality (2024)"
        generated_questions = app_state.generate_questions(topic)
        # With mocked AI response, fallback generates 3 questions
        assert len(generated_questions) == 3
        for question in generated_questions:
            assert question.question_text != ""
        logger.info("✅ Test 076 passed")
    
    def test_generate_questions_numeric_topic(self, app_state):
        """Test 077: Generate questions for numeric topic"""
        topic = "123456"
        generated_questions = app_state.generate_questions(topic)
        # With mocked AI response, fallback generates 3 questions
        assert len(generated_questions) == 3
        for question in generated_questions:
            assert topic in question.question_text
        logger.info("✅ Test 077 passed")
    
    def test_generate_questions_multiple_calls(self, app_state):
        """Test 078: Generate questions multiple times"""
        topics = ["Topic A", "Topic B", "Topic C"]
        for topic in topics:
            generated_questions = app_state.generate_questions(topic)
            # With mocked AI response, fallback generates 3 questions
            assert len(generated_questions) == 3
            for question in generated_questions:
                assert topic in question.question_text or topic.lower() in question.question_text.lower()
        logger.info("✅ Test 078 passed")
    
    def test_quick_start_customer_feedback(self, app_state):
        """Test 079: Quick start customer feedback survey"""
        app_state.quick_start_customer_feedback()
        
        # Should have created survey with questions
        assert app_state.survey_topic == "Customer Feedback"
        assert len(app_state.survey_questions) == 3  # Fallback generates 3 questions
        assert app_state.current_survey_id != ""
        
        # Should have created chat messages (1 intro + 3 questions)
        assert len(app_state.chat_history) >= 1
        # Check that survey questions were added to chat
        assert any("Customer Feedback" in msg.content for msg in app_state.chat_history)
        
        logger.info("✅ Test 079 passed")
    
    def test_quick_start_employee_survey(self, app_state):
        """Test 080: Quick start employee survey"""
        app_state.quick_start_employee_survey()
        
        # Should have created survey with questions
        assert app_state.survey_topic == "Employee Experience"
        assert len(app_state.survey_questions) == 3  # Fallback generates 3 questions
        assert app_state.current_survey_id != ""
        
        # Should have created chat messages (1 intro + 3 questions)
        assert len(app_state.chat_history) >= 1
        # Check that survey questions were added to chat
        assert any("Employee Experience" in msg.content for msg in app_state.chat_history)
        
        logger.info("✅ Test 080 passed")
    
    def test_quick_start_overwrite_existing(self, app_state):
        """Test 081: Quick start overwrites existing survey"""
        # First add some existing data
        app_state.add_question("Old question", "text")
        app_state.survey_topic = "Old Topic"
        
        # Quick start should overwrite
        app_state.quick_start_customer_feedback()
        
        # Should have overwritten with new survey
        assert app_state.survey_topic == "Customer Feedback"
        assert len(app_state.survey_questions) == 3  # Fallback generates 3 questions
        assert "Old question" not in [q.question_text for q in app_state.survey_questions]
        
        logger.info("✅ Test 081 passed")
    
    def test_quick_start_multiple_calls(self, app_state):
        """Test 082: Multiple quick start calls"""
        app_state.quick_start_customer_feedback()
        customer_count = len(app_state.survey_questions)
        app_state.quick_start_employee_survey()
        employee_count = len(app_state.survey_questions)
        assert customer_count == 3  # Fallback generates 3 questions
        assert employee_count == 3  # Fallback generates 3 questions
        assert app_state.survey_topic == "Employee Experience"
        logger.info("✅ Test 082 passed")

class TestReflexStateManagementExtreme:
    """Extreme state management testing with 50+ scenarios"""
    
    @pytest.fixture
    def app_state(self):
        from Validata_app.state.app_state import AppState
        state = AppState()
        state.reset_all_state()
        return state
    
    def test_initial_state_values(self, app_state):
        """Test 083: Initial state values are correct"""
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert app_state.refresh_token == ""
        assert app_state.user_email == ""
        assert app_state.auth_error == ""
        assert app_state.current_survey_id == ""
        assert app_state.survey_topic == ""
        assert len(app_state.survey_questions) == 0
        assert len(app_state.pending_questions_batch) == 0
        assert app_state.current_question_index == 0
        assert len(app_state.chat_history) == 0
        assert app_state.current_message == ""
        assert app_state.processing == False
        assert len(app_state.debug_logs) == 0
        assert app_state.show_debug == False
        assert app_state.status_message == "Initialized"
        logger.info("✅ Test 083 passed")
    
    def test_authentication_state_changes(self, app_state):
        """Test 084: Authentication state changes"""
        app_state.is_authenticated = True
        app_state.access_token = "test_token"
        app_state.refresh_token = "test_refresh"
        app_state.user_email = "test@example.com"
        assert app_state.is_authenticated == True
        assert app_state.access_token == "test_token"
        assert app_state.refresh_token == "test_refresh"
        assert app_state.user_email == "test@example.com"
        logger.info("✅ Test 084 passed")
    
    def test_survey_state_changes(self, app_state):
        """Test 085: Survey state changes"""
        app_state.current_survey_id = "survey_123"
        app_state.survey_topic = "Test Survey"
        app_state.current_question_index = 5
        assert app_state.current_survey_id == "survey_123"
        assert app_state.survey_topic == "Test Survey"
        assert app_state.current_question_index == 5
        logger.info("✅ Test 085 passed")
    
    def test_chat_state_changes(self, app_state):
        """Test 086: Chat state changes"""
        app_state.current_message = "Test message"
        app_state.processing = True
        assert app_state.current_message == "Test message"
        assert app_state.processing == True
        logger.info("✅ Test 086 passed")
    
    def test_debug_state_changes(self, app_state):
        """Test 087: Debug state changes"""
        app_state.show_debug = True
        assert app_state.show_debug == True
        logger.info("✅ Test 087 passed")
    
    def test_status_message_changes(self, app_state):
        """Test 088: Status message changes"""
        app_state.status_message = "Custom status"
        assert app_state.status_message == "Custom status"
        logger.info("✅ Test 088 passed")
    
    def test_state_isolation(self, app_state):
        """Test 089: State changes don't affect other properties"""
        original_topic = app_state.survey_topic
        app_state.is_authenticated = True
        assert app_state.survey_topic == original_topic
        assert app_state.is_authenticated == True
        logger.info("✅ Test 089 passed")
    
    def test_get_auth_headers_with_token(self, app_state):
        """Test 090: Get auth headers with valid token"""
        app_state.access_token = "bearer_token_123"
        headers = app_state.get_auth_headers()
        expected_headers = {"Authorization": "Bearer bearer_token_123"}
        assert headers == expected_headers
        logger.info("✅ Test 090 passed")
    
    def test_get_auth_headers_empty_token(self, app_state):
        """Test 091: Get auth headers with empty token"""
        app_state.access_token = ""
        headers = app_state.get_auth_headers()
        assert headers == {}
        logger.info("✅ Test 091 passed")
    
    def test_get_auth_headers_none_token(self, app_state):
        """Test 092: Get auth headers with None token"""
        app_state.access_token = None
        headers = app_state.get_auth_headers()
        assert headers == {}
        logger.info("✅ Test 092 passed")
    
    def test_get_auth_headers_whitespace_token(self, app_state):
        """Test 093: Get auth headers with whitespace token"""
        app_state.access_token = "   "
        headers = app_state.get_auth_headers()
        expected_headers = {"Authorization": "Bearer    "}
        assert headers == expected_headers
        logger.info("✅ Test 093 passed")
    
    def test_get_auth_headers_special_token(self, app_state):
        """Test 094: Get auth headers with special characters in token"""
        special_token = "token.with-special_chars123!@#"
        app_state.access_token = special_token
        headers = app_state.get_auth_headers()
        expected_headers = {"Authorization": f"Bearer {special_token}"}
        assert headers == expected_headers
        logger.info("✅ Test 094 passed")
    
    def test_get_auth_headers_long_token(self, app_state):
        """Test 095: Get auth headers with very long token"""
        long_token = "a" * 1000
        app_state.access_token = long_token
        headers = app_state.get_auth_headers()
        expected_headers = {"Authorization": f"Bearer {long_token}"}
        assert headers == expected_headers
        logger.info("✅ Test 095 passed")
    
    def test_on_load_frontend_only_mode(self, app_state):
        """Test 096: On load in frontend only mode"""
        app_state.on_load()
        assert app_state.status_message == "Application loaded successfully"
        logger.info("✅ Test 096 passed")
    
    def test_on_load_multiple_calls(self, app_state):
        """Test 097: Multiple on_load calls"""
        for i in range(5):
            app_state.on_load()
            assert app_state.status_message == "Application loaded successfully"
        logger.info("✅ Test 097 passed")

if __name__ == "__main__":
    pytest.main([__file__, "-vv", "--tb=short", "--maxfail=1"]) 