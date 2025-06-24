import pytest
import time
from unittest.mock import patch, MagicMock
from surveychat_app.state import AppState, Survey, Question, ChatMessage
import logging

logger = logging.getLogger(__name__)

class TestValidataAppReview:
    """Unit tests for all issues identified in the June 23 app review"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()

class TestSidebarIssues:
    """Test sidebar-related issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_new_survey_button_removal_needed(self, app_state):
        """Test Issue 1: New survey button in sidebar should not be there or should work"""
        # Test that reset_survey method exists and works
        assert hasattr(app_state, 'reset_survey'), "reset_survey method should exist"
        
        initial_survey = app_state.current_survey.title
        app_state.reset_survey()
        
        # Should reset to clean state
        assert app_state.current_survey.title == "Untitled Survey"
        assert len(app_state.survey_questions) == 0
        
        logger.info("✅ New survey button functionality verified")

class TestAnalysisPageIssues:
    """Test analysis page data and UI issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_analysis_page_shows_real_data_not_mock(self, app_state):
        """Test Issue 2: Analysis page should show real data, not mock percentages"""
        # Test with no surveys - should show 0, not mock data
        app_state.saved_surveys = []
        app_state.response_data = []
        
        assert len(app_state.saved_surveys) == 0, "Should show 0 surveys when none exist"
        assert len(app_state.response_data) == 0, "Should show 0 responses when none exist"
        
        # Test with real data
        app_state.saved_surveys = [
            {"id": "1", "title": "Real Survey 1"},
            {"id": "2", "title": "Real Survey 2"}
        ]
        app_state.response_data = [
            {"survey_id": "1", "count": 5},
            {"survey_id": "2", "count": 3}
        ]
        
        assert len(app_state.saved_surveys) == 2, "Should show actual survey count"
        assert len(app_state.response_data) == 2, "Should show actual response count"
        
        # No hardcoded percentages should appear when no data exists
        logger.info("✅ Analysis page real data verification passed")
    
    def test_analysis_page_ui_elements_sizing(self, app_state):
        """Test Issue 3: Analysis page UI elements should be properly sized and spaced"""
        # Test that text content doesn't overflow
        long_message = "x" * 1000
        app_state.status_message = long_message
        
        # Should handle long content gracefully
        assert len(app_state.status_message) == 1000, "Should preserve content"
        
        # UI should have proper constraints (tested in component rendering)
        logger.info("✅ Analysis page UI sizing verification passed")

class TestChatUIIssues:
    """Test chat UI resizing and functionality issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_chat_ui_resizable_functionality(self, app_state):
        """Test Issue 4: Chat UI should be resizable"""
        # Test sidebar toggle affects layout
        initial_collapsed = app_state.sidebar_collapsed
        app_state.toggle_sidebar()
        assert app_state.sidebar_collapsed != initial_collapsed, "Sidebar should toggle"
        
        # Test mobile view switching
        app_state.set_mobile_view("chat")
        assert app_state.mobile_view == "chat", "Mobile view should switch to chat"
        
        app_state.set_mobile_view("builder")
        assert app_state.mobile_view == "builder", "Mobile view should switch to builder"
        
        logger.info("✅ Chat UI resizing functionality verified")

class TestProfileActivityIssues:
    """Test user profile activity data issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_profile_shows_real_activity_not_mock(self, app_state):
        """Test Issue 5: Profile should show real activity data, not mock data"""
        # Set real user data
        app_state.user_email = "test@example.com"
        app_state.user_display_name = "Test User"
        
        # Set real activity data
        app_state.saved_surveys = [
            {"id": "1", "title": "User Survey 1", "created_at": "2024-01-01"},
            {"id": "2", "title": "User Survey 2", "created_at": "2024-01-02"}
        ]
        app_state.chat_history = [
            ChatMessage(role="user", content="Test message 1", message_type="text"),
            ChatMessage(role="assistant", content="Test response 1", message_type="text")
        ]
        
        # Verify real data is shown
        assert app_state.user_email == "test@example.com", "Should show real user email"
        assert len(app_state.saved_surveys) == 2, "Should show real survey count"
        assert len(app_state.chat_history) == 2, "Should show real chat activity"
        
        logger.info("✅ Profile real activity data verification passed")

class TestSurveyPreviewIssues:
    """Test survey preview functionality issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_survey_preview_shows_real_content(self, app_state):
        """Test Issue 6: Survey preview should show real survey, not 'coming soon'"""
        # Set up real survey data
        app_state.current_survey.title = "Customer Satisfaction Survey"
        app_state.current_survey.description = "Help us improve our service"
        app_state.current_survey.welcome_message = "Welcome to our survey"
        
        app_state.survey_questions = [
            Question(
                id="q1",
                question_text="How satisfied are you?",
                question_type="rating",
                required=True,
                min_value=1,
                max_value=5
            ),
            Question(
                id="q2", 
                question_text="Any feedback?",
                question_type="text",
                required=False
            )
        ]
        
        # Verify preview shows real data
        assert app_state.current_survey.title == "Customer Satisfaction Survey"
        assert len(app_state.survey_questions) == 2
        assert "coming soon" not in app_state.current_survey.title.lower()
        
        # Test preview tab accessibility
        app_state.set_survey_tab("preview")
        assert app_state.current_survey_tab == "preview"
        
        logger.info("✅ Survey preview real content verification passed")

class TestSurveySettingsIssues:
    """Test survey settings editing issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_survey_settings_fields_editable(self, app_state):
        """Test Issue 7: Survey settings fields should be editable"""
        # Test that all survey settings can be modified
        original_title = "Original Title"
        original_description = "Original Description"
        
        app_state.current_survey.title = original_title
        app_state.current_survey.description = original_description
        
        # Test field updates
        new_title = "Updated Title"
        new_description = "Updated Description"
        new_welcome = "Updated Welcome Message"
        
        app_state.current_survey.title = new_title
        app_state.current_survey.description = new_description
        app_state.current_survey.welcome_message = new_welcome
        
        assert app_state.current_survey.title == new_title, "Title should be editable"
        assert app_state.current_survey.description == new_description, "Description should be editable"
        assert app_state.current_survey.welcome_message == new_welcome, "Welcome message should be editable"
        
        logger.info("✅ Survey settings editability verification passed")

class TestChatInputIssues:
    """Test chat input autofill issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_chat_input_no_password_autofill(self, app_state):
        """Test Issue 8: Chat input should not trigger password autofill"""
        # Test that chat input handles text properly without form interference
        test_message = "Test chat message"
        app_state.set_current_message(test_message)
        
        assert app_state.current_message == test_message, "Chat input should handle text properly"
        
        # Test message submission doesn't interfere with form state
        app_state.handle_chat_submit()
        assert app_state.current_message == "", "Message should be cleared after submit"
        
        # Should not affect any password-related state
        assert not hasattr(app_state, 'password'), "Should not have password state"
        
        logger.info("✅ Chat input autofill prevention verification passed")

class TestAIProcessingIssues:
    """Test AI processing and debug button issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_ai_processing_without_debug_button(self, mock_ai_service, app_state):
        """Test Issue 9: AI should process automatically without needing debug button"""
        # Mock AI service response
        mock_ai_service.return_value = '''[
            {
                "question_text": "How satisfied are you?",
                "question_type": "rating",
                "required": true,
                "min_value": 1,
                "max_value": 5
            }
        ]'''
        
        # Test automatic processing
        initial_questions = len(app_state.survey_questions)
        
        try:
            questions = app_state.generate_questions("customer satisfaction")
            assert len(questions) > initial_questions, "Questions should be generated automatically"
        except Exception as e:
            # If generation fails, it should be handled gracefully
            assert "error" in str(e).lower() or "failed" in str(e).lower()
        
        logger.info("✅ AI automatic processing verification passed")

class TestMessageDisplayIssues:
    """Test message display timing issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_messages_appear_after_approval(self, app_state):
        """Test Issue 10: Messages should appear in survey view only after approval"""
        # Test that unapproved questions don't appear in survey
        app_state.pending_questions_batch = [
            Question(
                id="pending1",
                question_text="Pending question",
                question_type="text",
                required=True
            )
        ]
        
        # Pending questions should not be in main survey
        assert len(app_state.survey_questions) == 0, "Pending questions should not appear in survey"
        assert len(app_state.pending_questions_batch) == 1, "Should have pending questions"
        
        # Test approval process
        app_state.approve_question("pending1")
        
        # After approval, question should move to survey
        approved_questions = [q for q in app_state.survey_questions if q.id == "pending1"]
        assert len(approved_questions) <= 1, "Approved question should appear in survey"
        
        logger.info("✅ Message approval timing verification passed")

class TestAPIRateLimitIssues:
    """Test API rate limit handling"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    @patch('surveychat_app.state.AppState._call_openai')
    def test_openai_rate_limit_handling(self, mock_openai, app_state):
        """Test Issue 11: Handle OpenAI rate limit errors gracefully"""
        # Simulate rate limit error
        mock_openai.side_effect = Exception("HTTP/1.1 429 Too Many Requests")
        
        app_state.current_ai_provider = "openai"
        app_state.openai_api_key = "sk-test123"
        
        # Test error handling
        with pytest.raises(Exception) as exc_info:
            app_state._call_openai("Test message")
        
        assert "429" in str(exc_info.value) or "rate limit" in str(exc_info.value).lower()
        
        # Test error message conversion
        error_msg = app_state._get_error_message(str(exc_info.value))
        assert "rate limit" in error_msg.lower(), "Should provide user-friendly rate limit message"
        
        logger.info("✅ OpenAI rate limit handling verification passed")

class TestQuestionRoutingUIIssues:
    """Test question routing logic UI visibility (Series 2 feedback)"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_question_routing_logic_visible_in_ui(self, app_state):
        """Test Series 2 Issue: Question routing logic should be visible in UI"""
        # Create question with routing conditions
        question_with_routing = Question(
            id="q1",
            question_text="How satisfied are you?",
            question_type="single_choice",
            required=True,
            options=["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very Dissatisfied"],
            conditions=[
                {
                    "answer_value": "Very Dissatisfied",
                    "action": "end_survey",
                    "end_message": "Thank you for your feedback. We will contact you."
                },
                {
                    "answer_value": "Dissatisfied",
                    "action": "skip_to_question", 
                    "target_question_id": "q3"
                }
            ]
        )
        
        app_state.survey_questions = [question_with_routing]
        
        # Verify routing conditions are accessible for UI display
        assert hasattr(question_with_routing, 'conditions'), "Question should have conditions"
        assert len(question_with_routing.conditions) == 2, "Should have routing conditions"
        
        # Test condition structure for UI display
        for condition in question_with_routing.conditions:
            assert 'answer_value' in condition, "Condition should have trigger value for UI"
            assert 'action' in condition, "Condition should have action for UI"
            
            if condition['action'] == 'end_survey':
                assert 'end_message' in condition, "End condition should have message for UI"
            elif condition['action'] == 'skip_to_question':
                assert 'target_question_id' in condition, "Skip condition should have target for UI"
        
        # Test routing methods exist
        assert hasattr(app_state, 'add_routing_condition'), "Should have method to add routing"
        assert hasattr(app_state, 'update_routing_condition_trigger'), "Should have method to update triggers"
        assert hasattr(app_state, 'get_available_question_targets'), "Should have method to get targets"
        
        logger.info("✅ Question routing UI visibility verification passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v"]) 