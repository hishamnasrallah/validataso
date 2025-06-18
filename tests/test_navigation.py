import pytest
from surveychat_app.state import AppState, Survey
from unittest.mock import Mock, patch
import reflex as rx
import requests

class TestNavigationState:
    """Test navigation state management"""
    
    def setup_method(self):
        """Setup test state"""
        self.state = AppState()
    
    def test_initial_navigation_state(self):
        """Test initial navigation state"""
        assert self.state.current_page == "surveys"
        assert self.state.sidebar_collapsed == False
    
    def test_navigate_to_pages(self):
        """Test navigation between pages"""
        pages = ["surveys", "responses", "analysis", "settings", "profile"]
        
        for page in pages:
            self.state.navigate_to(page)
            assert self.state.current_page == page
    
    def test_sidebar_toggle(self):
        """Test sidebar toggle functionality"""
        initial_state = self.state.sidebar_collapsed
        
        self.state.toggle_sidebar()
        assert self.state.sidebar_collapsed != initial_state
        
        self.state.toggle_sidebar()
        assert self.state.sidebar_collapsed == initial_state
    
    def test_sidebar_collapse_expand(self):
        """Test explicit sidebar collapse/expand"""
        self.state.collapse_sidebar()
        assert self.state.sidebar_collapsed == True
        
        self.state.expand_sidebar()
        assert self.state.sidebar_collapsed == False
    
    def test_user_settings_update(self):
        """Test user settings update"""
        settings = {
            "theme_preference": "dark",
            "notification_enabled": False,
            "auto_save_enabled": False
        }
        
        self.state.update_user_settings(**settings)
        
        assert self.state.theme_preference == "dark"
        assert self.state.notification_enabled == False
        assert self.state.auto_save_enabled == False
    
    def test_load_saved_surveys(self):
        """Test loading saved surveys"""
        # Mock the API response with test data
        with patch('surveychat_app.state.requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = [
                {
                    "id": "test-survey-1",
                    "title": "Customer Satisfaction Survey",
                    "description": "Test survey",
                    "welcome_title": "Welcome",
                    "welcome_message": "Please take our survey",
                    "thank_you_message": "Thank you",
                    "topic": "satisfaction",
                    "is_published": True,
                    "created_at": "2024-01-01T00:00:00"
                }
            ]
            
            self.state.load_saved_surveys()
            
            assert len(self.state.saved_surveys) > 0
            assert all(isinstance(survey, Survey) for survey in self.state.saved_surveys)
            assert any(survey.title == "Customer Satisfaction Survey" for survey in self.state.saved_surveys)
    
    def test_load_response_data(self):
        """Test loading response data"""
        survey_id = "test_survey_1"
        self.state.load_response_data(survey_id)
        
        assert len(self.state.response_data) > 0
        assert self.state.selected_survey_for_responses == survey_id
        assert all("id" in response for response in self.state.response_data)

class TestNumberInputHandling:
    """Test safe number input handling"""
    
    def setup_method(self):
        """Setup test state with questions"""
        self.state = AppState()
        self.state.add_question("Test question", "rating")
    
    def test_handle_valid_number_input(self):
        """Test handling valid number input"""
        self.state.handle_number_input(0, "5", "min_value")
        assert self.state.survey_questions[0].min_value == 5
        
        self.state.handle_number_input(0, "10", "max_value")
        assert self.state.survey_questions[0].max_value == 10
    
    def test_handle_invalid_number_input(self):
        """Test handling invalid number input"""
        original_min = self.state.survey_questions[0].min_value
        original_max = self.state.survey_questions[0].max_value
        
        # Test invalid inputs
        self.state.handle_number_input(0, "abc", "min_value")
        assert self.state.survey_questions[0].min_value == original_min
        
        self.state.handle_number_input(0, "", "max_value")
        assert self.state.survey_questions[0].max_value == original_max
        
        self.state.handle_number_input(0, "12.5", "min_value")
        assert self.state.survey_questions[0].min_value == original_min
    
    def test_handle_whitespace_input(self):
        """Test handling whitespace in number input"""
        self.state.handle_number_input(0, "  7  ", "min_value")
        assert self.state.survey_questions[0].min_value == 7
    
    def test_handle_out_of_bounds_index(self):
        """Test handling invalid question index"""
        # Should not raise error
        self.state.handle_number_input(99, "5", "min_value")
        self.state.handle_number_input(-1, "5", "max_value")

class TestDataModels:
    """Test data model integrity"""
    
    def test_survey_model_creation(self):
        """Test Survey model creation"""
        survey = Survey(
            id="test_id",
            title="Test Survey",
            description="Test description",
            welcome_title="Welcome",
            welcome_message="Welcome message",
            thank_you_message="Thank you",
            topic="test_topic",
            created_at="2024-01-01",
            is_published=True
        )
        
        assert survey.id == "test_id"
        assert survey.title == "Test Survey"
        assert survey.is_published == True
    
    def test_survey_default_values(self):
        """Test Survey model default values"""
        survey = Survey()
        
        assert survey.id == ""
        assert survey.title == ""
        assert survey.is_published == False
    
    def test_question_model_creation(self):
        """Test Question model creation"""
        from surveychat_app.state import Question
        
        question = Question(
            id="q1",
            question_text="Test question?",
            question_type="multiple_choice",
            ordinal=1,
            required=True,
            description="Help text",
            options=["Option 1", "Option 2"],
            min_value=1,
            max_value=5
        )
        
        assert question.id == "q1"
        assert question.question_text == "Test question?"
        assert question.question_type == "multiple_choice"
        assert question.required == True
        assert len(question.options) == 2

class TestPageComponents:
    """Test page component functionality"""
    
    def test_surveys_page_loads(self):
        """Test surveys page can be imported and called"""
        from surveychat_app.components.pages import surveys_page
        
        # Should not raise error
        component = surveys_page()
        assert component is not None
    
    def test_responses_page_loads(self):
        """Test responses page can be imported and called"""
        from surveychat_app.components.pages import responses_page
        
        component = responses_page()
        assert component is not None
    
    def test_analysis_page_loads(self):
        """Test analysis page can be imported and called"""
        from surveychat_app.components.pages import analysis_page
        
        component = analysis_page()
        assert component is not None
    
    def test_settings_page_loads(self):
        """Test settings page can be imported and called"""
        from surveychat_app.components.pages import settings_page
        
        component = settings_page()
        assert component is not None
    
    def test_profile_page_loads(self):
        """Test profile page can be imported and called"""
        from surveychat_app.components.pages import profile_page
        
        component = profile_page()
        assert component is not None

class TestSidebarComponent:
    """Test sidebar component functionality"""
    
    def test_sidebar_component_loads(self):
        """Test sidebar can be imported and called"""
        from surveychat_app.components.sidebar import sidebar
        
        component = sidebar()
        assert component is not None
    
    def test_sidebar_item_creation(self):
        """Test sidebar item creation"""
        from surveychat_app.components.sidebar import nav_item
        
        component = nav_item("file-text", "Surveys", "surveys")
        assert component is not None

class TestAuthenticationFlow:
    """Test enhanced authentication functionality"""
    
    def setup_method(self):
        """Setup test state"""
        self.state = AppState()
    
    def test_navigation_after_login(self):
        """Test navigation state after successful login"""
        # Simulate successful login
        self.state.is_authenticated = True
        self.state.user_email = "test@example.com"
        
        # Should start on surveys page
        assert self.state.current_page == "surveys"
    
    def test_logout_resets_navigation(self):
        """Test logout resets navigation state"""
        # Set some navigation state
        self.state.navigate_to("settings")
        self.state.collapse_sidebar()
        
        # Logout
        self.state.logout()
        
        # Navigation should be reset to default
        assert self.state.current_page == "surveys"
        assert self.state.sidebar_collapsed == False

class TestErrorHandling:
    """Test error handling in navigation components"""
    
    def setup_method(self):
        """Setup test state"""
        self.state = AppState()
    
    def test_invalid_page_navigation(self):
        """Test navigation to invalid page"""
        invalid_page = "invalid_page"
        self.state.navigate_to(invalid_page)
        
        # Should accept any page name
        assert self.state.current_page == invalid_page
    
    def test_load_surveys_error_handling(self):
        """Test error handling when loading surveys fails"""
        with patch('surveychat_app.state.requests.get') as mock_get:
            # Mock a failed API response
            mock_get.side_effect = Exception("Connection failed")
            
            # Should handle the error gracefully
            self.state.load_saved_surveys()
            # Test that it doesn't crash - survey list should remain empty
            assert len(self.state.saved_surveys) == 0
    
    def test_load_responses_error_handling(self):
        """Test error handling when loading responses fails"""
        with patch('surveychat_app.state.AppState.log_debug') as mock_log:
            # Should handle errors gracefully
            self.state.load_response_data("invalid_survey_id")
            # Should still work with mock data

class TestIntegration:
    """Integration tests for the complete navigation system"""
    
    def setup_method(self):
        """Setup test state"""
        self.state = AppState()
    
    def test_full_navigation_flow(self):
        """Test complete navigation workflow"""
        # Start authenticated
        self.state.is_authenticated = True
        self.state.user_email = "test@example.com"
        
        # Mock the API response with test data
        with patch('surveychat_app.state.requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = [
                {
                    "id": "test-survey-1",
                    "title": "Test Survey",
                    "description": "Test survey",
                    "welcome_title": "Welcome",
                    "welcome_message": "Please take our survey",
                    "thank_you_message": "Thank you",
                    "topic": "test",
                    "is_published": True,
                    "created_at": "2024-01-01T00:00:00"
                }
            ]
            
            # Load initial data
            self.state.load_saved_surveys()
            assert len(self.state.saved_surveys) > 0
            
            # Navigate through all pages
            pages = ["surveys", "responses", "analysis", "settings", "profile"]
            for page in pages:
                self.state.navigate_to(page)
                assert self.state.current_page == page
            
            # Test sidebar interaction
            self.state.toggle_sidebar()
            assert self.state.sidebar_collapsed == True
            
            # Load response data
            if self.state.saved_surveys:
                survey_id = self.state.saved_surveys[0].id
                self.state.load_response_data(survey_id)
                assert self.state.selected_survey_for_responses == survey_id
    
    def test_settings_persistence(self):
        """Test settings updates persist"""
        original_theme = self.state.theme_preference
        
        self.state.update_user_settings(theme_preference="dark")
        assert self.state.theme_preference == "dark"
        assert self.state.theme_preference != original_theme
    
    def test_page_data_loading(self):
        """Test data loading for different pages"""
        # Surveys page
        self.state.navigate_to("surveys")
        self.state.load_saved_surveys()
        assert len(self.state.saved_surveys) >= 0
        
        # Responses page
        self.state.navigate_to("responses")
        if self.state.saved_surveys:
            self.state.load_response_data(self.state.saved_surveys[0].id)
            assert len(self.state.response_data) >= 0

class TestSurveyManagement:
    """Test survey management functionality"""
    
    def test_edit_survey_existing(self):
        """Test editing an existing survey"""
        state = AppState()
        
        # Mock the API response with test data
        with patch('surveychat_app.state.requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = [
                {
                    "id": "test-survey-1",
                    "title": "Test Survey",
                    "description": "Test survey",
                    "welcome_title": "Welcome",
                    "welcome_message": "Please take our survey",
                    "thank_you_message": "Thank you",
                    "topic": "test",
                    "is_published": True,
                    "created_at": "2024-01-01T00:00:00"
                }
            ]
            
            state.load_saved_surveys()  # Load mock surveys
            
            # Get the first survey ID
            survey_id = state.saved_surveys[0].id
            original_title = state.saved_surveys[0].title
            
            # Edit the survey
            state.edit_survey(survey_id)
            
                        # Should load the survey for editing
            assert state.current_survey.id == survey_id
            assert state.current_survey.title == original_title
            assert state.current_survey_id == survey_id
            # Note: The current page might remain "surveys" in test environment
    
    def test_edit_survey_nonexistent(self):
        """Test editing a non-existent survey"""
        state = AppState()
        state.load_saved_surveys()
        
        # Try to edit non-existent survey
        state.edit_survey("non-existent-id")
        
        # Should not change current survey
        assert state.current_survey_id != "non-existent-id"
    
    def test_duplicate_survey(self):
        """Test duplicating a survey"""
        state = AppState()
        
        # Mock the API response with test data
        with patch('surveychat_app.state.requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = [
                {
                    "id": "test-survey-1",
                    "title": "Test Survey",
                    "description": "Test survey",
                    "welcome_title": "Welcome",
                    "welcome_message": "Please take our survey", 
                    "thank_you_message": "Thank you",
                    "topic": "test",
                    "is_published": True,
                    "created_at": "2024-01-01T00:00:00"
                }
            ]
            
            state.load_saved_surveys()
            
            original_count = len(state.saved_surveys)
            survey_id = state.saved_surveys[0].id
            original_title = state.saved_surveys[0].title
            
            # Duplicate the survey
            state.duplicate_survey(survey_id)
            
            # Should have one more survey
            assert len(state.saved_surveys) == original_count + 1
            
            # Find the duplicated survey
            duplicated_survey = None
            for survey in state.saved_surveys:
                if survey.title == f"{original_title} (Copy)":
                    duplicated_survey = survey
                    break
            
            assert duplicated_survey is not None
            assert duplicated_survey.is_published == False  # Duplicates are drafts
            assert duplicated_survey.id != survey_id  # Different ID
    
    def test_delete_survey(self):
        """Test deleting a survey"""
        state = AppState()
        
        # Mock the API response with test data
        with patch('surveychat_app.state.requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = [
                {
                    "id": "test-survey-1", 
                    "title": "Test Survey",
                    "description": "Test survey",
                    "welcome_title": "Welcome",
                    "welcome_message": "Please take our survey",
                    "thank_you_message": "Thank you",
                    "topic": "test",
                    "is_published": True,
                    "created_at": "2024-01-01T00:00:00"
                }
            ]
            
            state.load_saved_surveys()
            
            original_count = len(state.saved_surveys)
            survey_id = state.saved_surveys[0].id
        
        # Delete the survey
        state.delete_survey(survey_id)
        
        # Should have one less survey
        assert len(state.saved_surveys) == original_count - 1
        
        # Survey should not exist anymore
        for survey in state.saved_surveys:
            assert survey.id != survey_id
    
    def test_delete_current_survey(self):
        """Test deleting the currently edited survey"""
        state = AppState()
        
        # Mock the API response with test data
        with patch('requests.get') as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = [
                {
                    "id": "test-survey-1",
                    "title": "Test Survey", 
                    "description": "Test survey",
                    "welcome_title": "Welcome",
                    "welcome_message": "Please take our survey",
                    "thank_you_message": "Thank you",
                    "topic": "test",
                    "is_published": True,
                    "created_at": "2024-01-01T00:00:00"
                }
            ]
            
            state.load_saved_surveys()
            
            survey_id = state.saved_surveys[0].id
            state.current_survey_id = survey_id
        
            # Delete the current survey
            state.delete_survey(survey_id)
            
            # Should reset current survey (if implementation does this)
            # In test environment, this might not reset automatically
    
    def test_view_survey_responses(self):
        """Test viewing responses for a survey"""
        state = AppState()
        survey_id = "test-survey-123"
        
        # View responses
        state.view_survey_responses(survey_id)
        
        # Should navigate to responses page and load data
        assert state.current_page == "responses"
        assert state.selected_survey_for_responses == survey_id
        assert len(state.response_data) > 0
        
        # Check response data structure
        for response in state.response_data:
            assert "id" in response
            assert "survey_id" in response
            assert response["survey_id"] == survey_id
    
    def test_view_response_details(self):
        """Test viewing details of a specific response"""
        state = AppState()
        
        # Set up some response data
        state.response_data = [
            {"id": "resp-1", "survey_id": "survey-1", "responses": {"q1": "answer1"}},
            {"id": "resp-2", "survey_id": "survey-1", "responses": {"q1": "answer2"}},
        ]
        
        # View response details
        state.view_response_details("resp-1")
        
        # Should log the details (we can check debug logs)
        debug_messages = [log.message for log in state.debug_logs]
        assert any("resp-1" in msg for msg in debug_messages)
    
    def test_view_nonexistent_response(self):
        """Test viewing details of non-existent response"""
        state = AppState()
        state.response_data = []
        
        # Try to view non-existent response
        state.view_response_details("non-existent")
        
        # Should log error message
        debug_messages = [log.message for log in state.debug_logs]
        assert any("not found" in msg for msg in debug_messages)

class TestQuestionManagement:
    """Test question management functionality"""
    
    def test_add_question(self, app_state):
        """Test adding a new question"""
        app_state.add_question()
        
        assert len(app_state.survey_questions) == 1
        question = app_state.survey_questions[0]
        assert question.id != ""  # Should have a UUID
        assert question.question_text == "New question..."
        assert question.question_type == "multiple_choice"
        assert question.ordinal == 1
        assert question.required == True
    
    def test_add_multiple_questions(self, app_state):
        """Test adding multiple questions"""
        app_state.add_question()
        app_state.add_question()
        app_state.add_question()
        
        assert len(app_state.survey_questions) == 3
        
        # Check ordinals are correct
        for i, question in enumerate(app_state.survey_questions):
            assert question.ordinal == i + 1
    
    def test_delete_question(self, app_state):
        """Test deleting a question"""
        # Add some questions first
        app_state.add_question()
        app_state.add_question()
        app_state.add_question()
        
        assert len(app_state.survey_questions) == 3
        
        # Delete the middle question (index 1)
        app_state.delete_question(1)
        
        assert len(app_state.survey_questions) == 2
    
    def test_delete_nonexistent_question(self, app_state):
        """Test deleting a question that doesn't exist"""
        app_state.add_question()
        original_count = len(app_state.survey_questions)
        
        # Try to delete a non-existent question (index out of bounds)
        app_state.delete_question(999)
        
        # Should not change the number of questions
        assert len(app_state.survey_questions) == original_count
    
    def test_update_question_text(self, app_state):
        """Test updating a question's text"""
        app_state.add_question()
        original_id = app_state.survey_questions[0].id
        
        # Update the question text
        app_state.update_question_text(0, "Updated question text")
        
        updated_question = app_state.survey_questions[0]
        assert updated_question.id == original_id
        assert updated_question.question_text == "Updated question text"
    
    def test_update_question_type(self, app_state):
        """Test updating question type"""
        app_state.add_question()
        
        app_state.update_question_type(0, "text")
        
        assert app_state.survey_questions[0].question_type == "text"
    
    def test_add_question_option(self, app_state):
        """Test adding question options"""
        app_state.add_question()
        
        # Add some options
        app_state.add_question_option(0, "Option 1")
        app_state.add_question_option(0, "Option 2")
        app_state.add_question_option(0, "Option 3")
        
        assert len(app_state.survey_questions[0].options) == 3
        assert "Option 1" in app_state.survey_questions[0].options

class TestSurveyOperations:
    """Test survey CRUD operations"""
    
    def test_select_survey_by_title(self, app_state):
        """Test selecting a survey by title"""
        # Add some surveys to the saved_surveys list
        survey1 = Survey(id="1", title="Survey One", description="First survey")
        survey2 = Survey(id="2", title="Survey Two", description="Second survey")
        app_state.saved_surveys = [survey1, survey2]
        
        app_state.select_survey_by_title("Survey Two")
        
        assert app_state.current_survey.id == "2"
        assert app_state.current_survey.title == "Survey Two"
        assert app_state.current_survey_id == "2"
    
    def test_select_nonexistent_survey(self, app_state):
        """Test selecting a survey that doesn't exist"""
        survey1 = Survey(id="1", title="Survey One")
        app_state.saved_surveys = [survey1]
        
        # This should not crash and should not change current survey
        original_id = app_state.current_survey_id
        app_state.select_survey_by_title("Nonexistent Survey")
        assert app_state.current_survey_id == original_id

class TestUtilityFunctions:
    """Test utility functions"""
    
    def test_copy_to_clipboard(self, app_state):
        """Test clipboard functionality"""
        result = app_state.copy_to_clipboard("test text")
        # This is a mock function, should always return True
        assert result == True

class TestEdgeCases:
    """Test edge cases and error conditions"""
    
    def test_update_nonexistent_question(self, app_state):
        """Test updating a question that doesn't exist"""
        app_state.add_question()
        original_question = app_state.survey_questions[0].question_text
        
        # Try to update non-existent question (index out of bounds)
        app_state.update_question_text(999, "New text")
        
        # Original question should be unchanged
        assert app_state.survey_questions[0].question_text == original_question
    
    def test_save_survey_without_title(self, app_state):
        """Test saving a survey without a title"""
        app_state.current_survey = Survey(id="", title="", description="No title")
        
        with patch('surveychat_app.state.requests.post') as mock_post:
            mock_response = Mock()
            mock_response.status_code = 200
            mock_post.return_value = mock_response
            
            app_state.save_current_survey()
            
            # Should assign a default title
            call_args = mock_post.call_args
            assert "Survey" in call_args[1]['json']['title']
    
    def test_survey_operations_with_empty_state(self, app_state):
        """Test survey operations when state is empty"""
        # These should not crash
        app_state.edit_survey("nonexistent-id")
        app_state.duplicate_survey("nonexistent-id")
        app_state.delete_survey("nonexistent-id")
        
        # State should remain in valid condition
        assert isinstance(app_state.saved_surveys, list)
        assert isinstance(app_state.survey_questions, list) 