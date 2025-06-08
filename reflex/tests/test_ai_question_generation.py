import pytest
import json
from unittest.mock import Mock, patch, MagicMock
from surveychat_app.state import AppState, Question
import logging

logger = logging.getLogger(__name__)

class TestAIQuestionGeneration:
    """Test AI-driven question generation functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @pytest.fixture
    def mock_ai_response(self):
        """Mock AI response with valid JSON questions"""
        return '''[
            {
                "question_text": "How satisfied are you with our customer service?",
                "question_type": "rating",
                "description": "Rate from 1 to 5",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 5
            },
            {
                "question_text": "What is your favorite feature?",
                "question_type": "multiple_choice",
                "description": "Select the most important feature",
                "required": true,
                "options": ["Speed", "Quality", "Price", "Support"],
                "min_value": null,
                "max_value": null
            },
            {
                "question_text": "Any additional feedback?",
                "question_type": "text",
                "description": "Share your thoughts",
                "required": false,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]'''
    
    def test_create_question_generation_prompt(self, app_state):
        """Test 041: Create question generation prompt"""
        topic = "Customer Service"
        prompt = app_state._create_question_generation_prompt(topic)
        
        assert "Customer Service" in prompt
        assert "JSON array" in prompt
        assert "question_text" in prompt
        assert "question_type" in prompt
        assert "multiple_choice" in prompt
        assert "rating" in prompt
        assert "8-12" in prompt
        logger.info("✅ Test 041 passed")
    
    def test_parse_ai_questions_response_valid_json(self, app_state, mock_ai_response):
        """Test 042: Parse valid AI questions response"""
        topic = "Customer Service"
        questions = app_state._parse_ai_questions_response(mock_ai_response, topic)
        
        assert len(questions) == 3
        
        # Test first question (rating)
        q1 = questions[0]
        assert q1.question_text == "How satisfied are you with our customer service?"
        assert q1.question_type == "rating"
        assert q1.required == True
        assert q1.min_value == 1
        assert q1.max_value == 5
        assert q1.ordinal == 1
        
        # Test second question (multiple choice)
        q2 = questions[1]
        assert q2.question_text == "What is your favorite feature?"
        assert q2.question_type == "multiple_choice"
        assert q2.options == ["Speed", "Quality", "Price", "Support"]
        assert q2.ordinal == 2
        
        # Test third question (text)
        q3 = questions[2]
        assert q3.question_text == "Any additional feedback?"
        assert q3.question_type == "text"
        assert q3.required == False
        assert q3.ordinal == 3
        
        logger.info("✅ Test 042 passed")
    
    def test_parse_ai_questions_response_invalid_json(self, app_state):
        """Test 043: Parse invalid JSON response"""
        invalid_response = "[{invalid json structure here}]"
        topic = "Test Topic"
        
        with pytest.raises(Exception) as exc_info:
            app_state._parse_ai_questions_response(invalid_response, topic)
        
        assert "AI response was not valid JSON" in str(exc_info.value)
        logger.info("✅ Test 043 passed")
    
    def test_parse_ai_questions_response_no_json_array(self, app_state):
        """Test 044: Parse response with no JSON array"""
        response_without_array = "Here are some questions: Question 1, Question 2"
        topic = "Test Topic"
        
        with pytest.raises(Exception) as exc_info:
            app_state._parse_ai_questions_response(response_without_array, topic)
        
        assert "No JSON array found in AI response" in str(exc_info.value)
        logger.info("✅ Test 044 passed")
    
    def test_parse_ai_questions_response_empty_array(self, app_state):
        """Test 045: Parse empty JSON array"""
        empty_array = "[]"
        topic = "Test Topic"
        
        with pytest.raises(Exception) as exc_info:
            app_state._parse_ai_questions_response(empty_array, topic)
        
        assert "No valid questions parsed from AI response" in str(exc_info.value)
        logger.info("✅ Test 045 passed")
    
    def test_parse_ai_questions_response_invalid_question_type(self, app_state):
        """Test 046: Parse response with invalid question type"""
        invalid_type_response = '''[
            {
                "question_text": "Test question",
                "question_type": "invalid_type",
                "description": "",
                "required": true,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]'''
        topic = "Test Topic"
        
        questions = app_state._parse_ai_questions_response(invalid_type_response, topic)
        
        # Should default to "text" for invalid types
        assert len(questions) == 1
        assert questions[0].question_type == "text"
        logger.info("✅ Test 046 passed")
    
    def test_parse_ai_questions_response_missing_required_fields(self, app_state):
        """Test 047: Parse response with missing required fields"""
        missing_fields_response = '''[
            {
                "question_type": "text",
                "description": "Missing question_text"
            },
            {
                "question_text": "",
                "question_type": "text"
            },
            {
                "question_text": "Valid question",
                "question_type": "text"
            }
        ]'''
        topic = "Test Topic"
        
        questions = app_state._parse_ai_questions_response(missing_fields_response, topic)
        
        # Should only include the valid question
        assert len(questions) == 1
        assert questions[0].question_text == "Valid question"
        logger.info("✅ Test 047 passed")
    
    def test_set_survey_metadata(self, app_state):
        """Test 048: Set survey metadata"""
        topic = "Employee Satisfaction"
        app_state._set_survey_metadata(topic)
        
        assert app_state.current_survey.title == "Employee Satisfaction Survey"
        assert topic in app_state.current_survey.description
        assert topic.title() in app_state.current_survey.welcome_title
        assert "Employee Satisfaction" in app_state.current_survey.welcome_message
        assert "Employee Satisfaction" in app_state.current_survey.thank_you_message
        logger.info("✅ Test 048 passed")
    
    def test_create_fallback_questions(self, app_state):
        """Test 049: Create fallback questions"""
        topic = "Product Feedback"
        questions = app_state._create_fallback_questions(topic)
        
        assert len(questions) == 3
        assert all(isinstance(q, Question) for q in questions)
        assert questions[0].question_type == "rating"
        assert questions[1].question_type == "text"
        assert questions[2].question_type == "yes_no"
        
        # Check that topic is mentioned in questions
        assert any(topic in q.question_text for q in questions)
        logger.info("✅ Test 049 passed")
    
    @patch('surveychat_app.api.chat.call_ollama_directly')
    def test_generate_questions_success(self, mock_call_ollama_directly, app_state, mock_ai_response):
        """Test 050: Generate questions successfully"""
        mock_call_ollama_directly.return_value = mock_ai_response
        topic = "Customer Experience"
        
        questions = app_state.generate_questions(topic)
        
        assert len(questions) == 3
        assert all(isinstance(q, Question) for q in questions)
        mock_call_ollama_directly.assert_called_once()
        
        # Note: generate_questions no longer sets metadata - that's handled by advanced system
        # Test that the questions are valid
        assert questions[0].question_type == "rating"
        assert questions[1].question_type == "multiple_choice"
        assert questions[2].question_type == "text"
        logger.info("✅ Test 050 passed")
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_generate_questions_ai_failure(self, mock_call_ai_service, app_state):
        """Test 051: Generate questions when AI fails"""
        mock_call_ai_service.side_effect = Exception("AI service unavailable")
        topic = "Product Review"
        
        questions = app_state.generate_questions(topic)
        
        # Should fall back to basic questions
        assert len(questions) == 3
        assert all(isinstance(q, Question) for q in questions)
        logger.info("✅ Test 051 passed")
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_generate_questions_invalid_response(self, mock_call_ai_service, app_state):
        """Test 052: Generate questions with invalid AI response"""
        mock_call_ai_service.return_value = "Invalid response format"
        topic = "Service Quality"
        
        questions = app_state.generate_questions(topic)
        
        # Should fall back to basic questions
        assert len(questions) == 3
        assert all(isinstance(q, Question) for q in questions)
        logger.info("✅ Test 052 passed")


class TestQuestionValidation:
    """Test question validation and normalization"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    def test_parse_rating_question(self, app_state):
        """Test 053: Parse rating question correctly"""
        rating_response = '''[
            {
                "question_text": "Rate our service",
                "question_type": "rating",
                "description": "1-10 scale",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 10
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(rating_response, "test")
        q = questions[0]
        
        assert q.question_type == "rating"
        assert q.min_value == 1
        assert q.max_value == 10
        assert q.options == []
        logger.info("✅ Test 053 passed")
    
    def test_parse_multiple_choice_question(self, app_state):
        """Test 054: Parse multiple choice question correctly"""
        mc_response = '''[
            {
                "question_text": "Choose your preference",
                "question_type": "multiple_choice",
                "description": "Select one option",
                "required": true,
                "options": ["Option A", "Option B", "Option C"],
                "min_value": null,
                "max_value": null
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(mc_response, "test")
        q = questions[0]
        
        assert q.question_type == "multiple_choice"
        assert q.options == ["Option A", "Option B", "Option C"]
        assert q.min_value is None
        assert q.max_value is None
        logger.info("✅ Test 054 passed")
    
    def test_parse_text_question(self, app_state):
        """Test 055: Parse text question correctly"""
        text_response = '''[
            {
                "question_text": "Share your thoughts",
                "question_type": "text",
                "description": "Optional feedback",
                "required": false,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(text_response, "test")
        q = questions[0]
        
        assert q.question_type == "text"
        assert q.required == False
        assert q.options == []
        logger.info("✅ Test 055 passed")
    
    def test_parse_yes_no_question(self, app_state):
        """Test 056: Parse yes/no question correctly"""
        yn_response = '''[
            {
                "question_text": "Would you recommend us?",
                "question_type": "yes_no",
                "description": "",
                "required": true,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(yn_response, "test")
        q = questions[0]
        
        assert q.question_type == "yes_no"
        assert q.required == True
        logger.info("✅ Test 056 passed")
    
    def test_parse_email_question(self, app_state):
        """Test 057: Parse email question correctly"""
        email_response = '''[
            {
                "question_text": "Enter your email",
                "question_type": "email",
                "description": "For follow-up",
                "required": false,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(email_response, "test")
        q = questions[0]
        
        assert q.question_type == "email"
        assert q.required == False
        logger.info("✅ Test 057 passed")
    
    def test_parse_number_question(self, app_state):
        """Test 058: Parse number question correctly"""
        number_response = '''[
            {
                "question_text": "How many times per week?",
                "question_type": "number",
                "description": "Enter a number",
                "required": true,
                "options": [],
                "min_value": 0,
                "max_value": 7
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(number_response, "test")
        q = questions[0]
        
        assert q.question_type == "number"
        assert q.min_value == 0
        assert q.max_value == 7
        logger.info("✅ Test 058 passed")


class TestQuestionGenerationEdgeCases:
    """Test edge cases in question generation"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    def test_parse_mixed_case_question_types(self, app_state):
        """Test 059: Parse question types with mixed case"""
        mixed_case_response = '''[
            {
                "question_text": "Test question 1",
                "question_type": "MULTIPLE_CHOICE",
                "description": "",
                "required": true,
                "options": ["A", "B"],
                "min_value": null,
                "max_value": null
            },
            {
                "question_text": "Test question 2",
                "question_type": "Rating",
                "description": "",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 5
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(mixed_case_response, "test")
        
        assert len(questions) == 2
        assert questions[0].question_type == "multiple_choice"  # normalized to lowercase
        assert questions[1].question_type == "rating"  # normalized to lowercase
        logger.info("✅ Test 059 passed")
    
    def test_parse_questions_with_extra_whitespace(self, app_state):
        """Test 060: Parse questions with extra whitespace"""
        whitespace_response = '''[
            {
                "question_text": "  How satisfied are you?  ",
                "question_type": " text ",
                "description": "  Please share  ",
                "required": true,
                "options": [],
                "min_value": null,
                "max_value": null
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(whitespace_response, "test")
        q = questions[0]
        
        assert q.question_text == "How satisfied are you?"  # whitespace stripped
        assert q.question_type == "text"  # whitespace stripped
        assert q.description == "Please share"  # whitespace stripped
        logger.info("✅ Test 060 passed")
    
    def test_parse_questions_with_special_characters(self, app_state):
        """Test 061: Parse questions with special characters"""
        special_chars_response = '''[
            {
                "question_text": "What's your #1 priority? (1-10 scale)",
                "question_type": "rating",
                "description": "Rate 1-10: best→worst",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 10
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(special_chars_response, "test")
        q = questions[0]
        
        assert "#1" in q.question_text
        assert "→" in q.description
        assert q.question_type == "rating"
        logger.info("✅ Test 061 passed")
    
    def test_parse_large_number_of_questions(self, app_state):
        """Test 062: Parse large number of questions"""
        # Generate 20 questions
        questions_data = []
        for i in range(1, 21):
            questions_data.append({
                "question_text": f"Question {i}",
                "question_type": "text",
                "description": f"Description {i}",
                "required": i % 2 == 0,  # Every other required
                "options": [],
                "min_value": None,
                "max_value": None
            })
        
        large_response = json.dumps(questions_data)
        questions = app_state._parse_ai_questions_response(large_response, "test")
        
        assert len(questions) == 20
        assert questions[0].ordinal == 1
        assert questions[19].ordinal == 20
        assert questions[1].required == True  # Even index (2nd question)
        assert questions[0].required == False  # Odd index (1st question)
        logger.info("✅ Test 062 passed")
    
    def test_parse_questions_with_unicode(self, app_state):
        """Test 063: Parse questions with Unicode characters"""
        unicode_response = '''[
            {
                "question_text": "¿Cómo calificarías nuestro servicio? 🌟",
                "question_type": "rating",
                "description": "Por favor evalúa del 1 al 5 ⭐",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 5
            }
        ]'''
        
        questions = app_state._parse_ai_questions_response(unicode_response, "test")
        q = questions[0]
        
        assert "¿Cómo" in q.question_text
        assert "🌟" in q.question_text
        assert "⭐" in q.description
        logger.info("✅ Test 063 passed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"]) 