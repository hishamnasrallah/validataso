"""
Comprehensive unit tests for app_state.py to improve coverage.

This module tests the core functionality of the AppState class including
authentication, survey generation, AI integration, and state management.
"""

import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime
import json

from Validata_app.state.app_state import AppState
from Validata_app.models.survey_question import SurveyQuestion


class TestAppStateInitialization:
    """Test AppState initialization and basic properties."""
    
    def test_app_state_creation(self):
        """Test that AppState can be created successfully."""
        state = AppState()
        assert state is not None
        assert hasattr(state, 'current_page')
        assert hasattr(state, 'chat_history')
        assert hasattr(state, 'survey_questions')
    
    def test_initial_values(self):
        """Test initial values of AppState properties."""
        state = AppState()
        assert state.current_page == "surveys"
        assert state.chat_history == []
        assert state.survey_questions == []
        assert state.is_authenticated == False
        assert state.current_user_email == ""
        assert state.survey_topic == ""
    
    def test_app_state_has_required_attributes(self):
        """Test that AppState has all required attributes."""
        state = AppState()
        # Test for key attributes that should exist
        assert hasattr(state, 'current_page')
        assert hasattr(state, 'chat_history')
        assert hasattr(state, 'survey_questions')
        assert hasattr(state, 'is_authenticated')
        assert hasattr(state, 'current_user_email')
        assert hasattr(state, 'survey_topic')


class TestQuestionManagement:
    """Test question management functionality."""
    
    def test_update_question_text(self):
        """Test updating question text."""
        state = AppState()
        # Add a test question
        question = SurveyQuestion(
            question_text="Original question",
            question_type="text",
            options=[]
        )
        state.survey_questions = [question]
        
        # Update question text
        state.update_question_text(0, "Updated question")
        assert state.survey_questions[0].question_text == "Updated question"
    
    def test_update_question_text_invalid_index(self):
        """Test updating question text with invalid index."""
        state = AppState()
        # Should not raise error for invalid index
        state.update_question_text(0, "Updated question")
        assert len(state.survey_questions) == 0
    
    def test_is_ready_to_send(self):
        """Test checking if ready to send message."""
        state = AppState()
        
        # Initially should not be ready
        assert not state.is_ready_to_send()
        
        # Set message input
        state.current_message = "Test message"
        assert state.is_ready_to_send()
        
        # Test with empty message
        state.current_message = ""
        assert not state.is_ready_to_send()
        
        # Test with whitespace-only message
        state.current_message = "   "
        assert not state.is_ready_to_send()


class TestAIServiceIntegration:
    """Test AI service integration."""
    
    def test_call_ai_service(self):
        """Test calling AI service."""
        state = AppState()
        state._test_mode = True  # Enable simple testing mode
        
        # Mock the requests.post call directly
        with patch('requests.post') as mock_post:
            mock_response = MagicMock()
            mock_response.text = "AI response"
            mock_post.return_value = mock_response
            
            response = state.call_ai_service("Test message")
            assert response == "AI response"
    
    def test_call_ollama(self):
        """Test calling Ollama service."""
        state = AppState()
        state._test_mode = True  # Enable simple testing mode
        
        # Mock the actual HTTP request
        with patch('requests.post') as mock_post:
            mock_response = MagicMock()
            mock_response.text = "Ollama response"
            mock_post.return_value = mock_response
            
            response = state._call_ollama("Test message")
            assert response == "Ollama response"
    
    def test_call_ollama_error_handling(self):
        """Test error handling in Ollama calls."""
        state = AppState()
        state._test_mode = True  # Enable simple testing mode
        
        # Mock a failed request
        with patch('requests.post', side_effect=Exception("Connection error")):
            response = state._call_ollama("Test message")
            assert "Error" in response or response == ""
    
    def test_create_question_generation_prompt(self):
        """Test creating question generation prompt."""
        state = AppState()
        
        prompt = state._create_question_generation_prompt("customer satisfaction")
        assert "customer satisfaction" in prompt
        assert "survey" in prompt.lower()
        assert "questions" in prompt.lower()


class TestSurveyGeneration:
    """Test survey generation functionality."""
    
    def test_parse_ai_questions_response(self):
        """Test parsing AI questions response."""
        state = AppState()
        
        # Test with JSON response
        json_response = '''[
            {"question": "What is your name?", "type": "text"},
            {"question": "How old are you?", "type": "number"}
        ]'''
        
        questions = state._parse_ai_questions_response(json_response, "test topic")
        assert len(questions) == 2
        assert questions[0].question_text == "What is your name?"
        assert questions[0].question_type == "text"
    
    def test_parse_natural_language_questions(self):
        """Test parsing natural language questions."""
        state = AppState()
        
        # Test with numbered questions
        nl_response = """
        1. What is your name?
        2. How old are you?
        3. What is your favorite color?
        """
        
        questions = state._parse_natural_language_questions(nl_response, "test topic")
        assert len(questions) >= 3
        assert any("name" in q.question_text.lower() for q in questions)
    
    def test_set_survey_metadata(self):
        """Test setting survey metadata."""
        state = AppState()
        
        state._set_survey_metadata("customer satisfaction")
        assert state.survey_topic == "customer satisfaction"
        assert "customer satisfaction" in state.survey_description.lower()
    
    def test_clean_ai_response_for_json(self):
        """Test cleaning AI response for JSON parsing."""
        state = AppState()
        
        # Test with markdown code blocks
        dirty_response = '''```json
        {"key": "value"}
        ```'''
        
        clean_response = state._clean_ai_response_for_json(dirty_response)
        assert clean_response == '{"key": "value"}'
        
        # Test with already clean JSON
        clean_input = '{"key": "value"}'
        clean_output = state._clean_ai_response_for_json(clean_input)
        assert clean_output == '{"key": "value"}'


class TestProviderManagement:
    """Test AI provider management."""
    
    def test_get_provider_display_name(self):
        """Test getting provider display name."""
        state = AppState()
        
        assert state.get_provider_display_name("gpt-4") == "GPT-4"
        assert state.get_provider_display_name("claude-3") == "Claude-3"
        assert state.get_provider_display_name("llama-2") == "Llama-2"
        assert state.get_provider_display_name("unknown") == "Unknown"
    
    def test_close_model_selector(self):
        """Test closing model selector."""
        state = AppState()
        
        # Open model selector first
        state.show_model_selector = True
        
        # Close it
        state.close_model_selector()
        assert not state.show_model_selector
    
    def test_set_custom_models(self):
        """Test setting custom models."""
        state = AppState()
        
        models = ["custom-model-1", "custom-model-2"]
        state.set_custom_models(models)
        assert state.custom_models == models
    
    def test_add_custom_model(self):
        """Test adding custom model."""
        state = AppState()
        
        # Add first model
        state.add_custom_model("custom-model-1")
        assert "custom-model-1" in state.custom_models
        
        # Add second model
        state.add_custom_model("custom-model-2")
        assert len(state.custom_models) == 2
        assert "custom-model-2" in state.custom_models


class TestMessageHandling:
    """Test message handling functionality."""
    
    def test_quick_send(self):
        """Test quick send functionality."""
        state = AppState()
        
        # Test quick send functionality directly
        initial_chat_length = len(state.chat_history)
        state.quick_send("Test message")
        
        # Verify the message was processed
        assert len(state.chat_history) > initial_chat_length
        # Verify the current message was set
        assert state.current_message == "Test message"
    
    def test_format_question_for_approval(self):
        """Test formatting question for approval."""
        state = AppState()
        
        # This method should return a dict or None
        result = state._format_question_for_approval("test question")
        assert result is None or isinstance(result, (dict, str))
    
    def test_approve_question_batch(self):
        """Test approving question batch."""
        state = AppState()
        
        # Test with a batch ID
        result = state.approve_question_batch("test_batch_id")
        assert result is None
    
    def test_reject_question_batch(self):
        """Test rejecting question batch."""
        state = AppState()
        
        # Test with question IDs
        result = state.reject_question_batch(["q1", "q2"])
        assert result is None


class TestAuthenticationMethods:
    """Test authentication-related methods."""
    
    def test_authenticate_user(self):
        """Test user authentication."""
        state = AppState()
        
        # Set valid credentials
        state.signin_email = "test@validata.com"
        state.signin_password = "SecurePass123!"
        
        result = state.authenticate_user()
        assert result is True
        assert state.is_authenticated is True
        assert state.current_user_email == "test@validata.com"
    
    def test_authenticate_user_invalid_credentials(self):
        """Test authentication with invalid credentials."""
        state = AppState()
        
        # Set invalid credentials
        state.signin_email = "invalid@example.com"
        state.signin_password = "wrongpass"
        
        result = state.authenticate_user()
        assert result is False
        assert state.is_authenticated is False
        assert "Invalid credentials" in state.signin_error_message
    
    def test_authenticate_user_empty_credentials(self):
        """Test authentication with empty credentials."""
        state = AppState()
        
        # Empty credentials
        state.signin_email = ""
        state.signin_password = ""
        
        result = state.authenticate_user()
        assert result is False
        assert state.is_authenticated is False
    
    def test_validate_email_format(self):
        """Test email format validation."""
        state = AppState()
        
        # Valid email
        state.signin_email = "test@example.com"
        assert state.validate_email_format() is True
        assert state.email_validation_error == ""
        
        # Invalid email
        state.signin_email = "invalid-email"
        assert state.validate_email_format() is False
        assert "Invalid email format" in state.email_validation_error
        
        # Empty email
        state.signin_email = ""
        assert state.validate_email_format() is False
        assert "Email is required" in state.email_validation_error


class TestSurveyWorkflow:
    """Test survey workflow functionality."""
    
    def test_process_survey_generation(self):
        """Test survey generation process."""
        state = AppState()
        
        # Test with valid topic
        state.process_survey_generation("customer satisfaction")
        assert state.survey_topic == "customer satisfaction"
        assert len(state.survey_questions) >= 3  # Should generate fallback questions
    
    def test_start_advanced_survey_generation(self):
        """Test starting advanced survey generation."""
        state = AppState()
        
        # Test with a topic
        result = state.start_advanced_survey_generation("customer satisfaction")
        assert result is None
    
    def test_remove_typing_messages(self):
        """Test removing typing messages."""
        state = AppState()
        
        # This is a stub method, should not raise error
        result = state._remove_typing_messages()
        assert result is None


class TestExtractMethods:
    """Test extraction methods."""
    
    def test_extract_thinking_tags(self):
        """Test extracting thinking tags."""
        state = AppState()
        
        # Test with thinking tags
        response_with_tags = "<thinking>This is thinking content</thinking>Here are the questions"
        thinking, questions = state._extract_thinking_tags(response_with_tags)
        assert thinking == "This is thinking content"
        assert questions == "Here are the questions"
        
        # Test without thinking tags
        response_without_tags = "Just questions here"
        thinking, questions = state._extract_thinking_tags(response_without_tags)
        assert thinking == ""
        assert questions == "Just questions here"
    
    def test_extract_topic_from_input(self):
        """Test extracting topic from input."""
        state = AppState()
        
        # Test with "about" keyword
        input_with_about = "Create a survey about customer satisfaction"
        topic = state._extract_topic_from_input(input_with_about)
        assert topic == "customer satisfaction"
        
        # Test with "for" keyword
        input_with_for = "Generate questions for employee feedback"
        topic = state._extract_topic_from_input(input_with_for)
        assert topic == "employee feedback"
        
        # Test with fallback
        input_fallback = "I need a survey for testing"
        topic = state._extract_topic_from_input(input_fallback)
        assert "testing" in topic or topic == "General Survey"
    
    def test_extract_questions_from_response(self):
        """Test extracting questions from response."""
        state = AppState()
        
        # Test with JSON response
        json_response = '''[
            {"question": "What is your name?", "type": "text"},
            {"question": "How old are you?", "type": "number"}
        ]'''
        
        questions = state._extract_questions_from_response(json_response)
        assert len(questions) == 2
        assert questions[0].question_text == "What is your name?"
        
        # Test with invalid JSON
        invalid_response = "This is not JSON"
        questions = state._extract_questions_from_response(invalid_response)
        assert len(questions) >= 3  # Should fallback to numbered questions
    
    def test_extract_numbered_questions(self):
        """Test extracting numbered questions."""
        state = AppState()
        
        # Test with numbered list
        numbered_response = """
        1. What is your name?
        2. How old are you?
        3. What is your favorite color?
        """
        
        questions = state._extract_numbered_questions(numbered_response)
        assert len(questions) == 3
        assert questions[0].question_text == "What is your name?"
        assert questions[1].question_text == "How old are you?"
        assert questions[2].question_text == "What is your favorite color?"
        
        # Test with no numbered questions
        no_numbers_response = "Just some text without numbers"
        questions = state._extract_numbered_questions(no_numbers_response)
        assert len(questions) >= 3  # Should fallback to default questions


class TestEdgeCases:
    """Test edge cases and error conditions."""
    
    def test_empty_survey_topic(self):
        """Test handling empty survey topic."""
        state = AppState()
        
        state.process_survey_generation("")
        assert state.survey_topic == "General Survey"
        assert len(state.survey_questions) >= 3
    
    def test_none_values_handling(self):
        """Test handling None values."""
        state = AppState()
        
        # Test with None email
        state.signin_email = None
        result = state.validate_email_format()
        assert result is False
        
        # Test with None password
        state.signin_password = None
        result = state.authenticate_user()
        assert result is False
    
    def test_large_input_handling(self):
        """Test handling large inputs."""
        state = AppState()
        
        # Test with very long topic
        long_topic = "a" * 1000
        state.process_survey_generation(long_topic)
        assert state.survey_topic == long_topic
        
        # Test with very long message
        long_message = "b" * 1000
        state.quick_send(long_message)
        # Should not raise error
    
    def test_special_characters_handling(self):
        """Test handling special characters."""
        state = AppState()
        
        # Test with special characters in topic
        special_topic = "Survey about @#$%^&*() characters"
        state.process_survey_generation(special_topic)
        assert state.survey_topic == special_topic
        
        # Test with Unicode characters
        unicode_topic = "Survey about 中文 characters"
        state.process_survey_generation(unicode_topic)
        assert state.survey_topic == unicode_topic 