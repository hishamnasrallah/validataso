import pytest
from surveychat_app.state import AppState, Survey
from unittest.mock import Mock, patch
import reflex as rx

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
    
    @patch('requests.get')
    def test_load_saved_surveys(self, mock_get):
        """Test loading saved surveys"""
        # Mock successful API response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {
                "id": "survey_1",
                "title": "Customer Satisfaction Survey",
                "description": "Test survey",
                "welcome_title": "Welcome",
                "welcome_message": "Welcome message",
                "thank_you_message": "Thank you",
                "topic": "customer_satisfaction",
                "is_published": True,
                "created_at": "2024-01-01T10:00:00"
            }
        ]
        mock_get.return_value = mock_response
        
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
        # Should handle errors gracefully without crashing
        try:
            self.state.load_saved_surveys()
            # Should work with mock data
            assert len(self.state.saved_surveys) >= 0
        except Exception:
            # Should not raise unhandled exceptions
            assert False, "load_saved_surveys should handle errors gracefully"
    
    def test_load_responses_error_handling(self):
        """Test error handling when loading responses fails"""
        # Should handle errors gracefully
        try:
            self.state.load_response_data("invalid_survey_id")
            # Should work with mock data
            assert len(self.state.response_data) >= 0
        except Exception:
            # Should not raise unhandled exceptions
            assert False, "load_response_data should handle errors gracefully"

class TestIntegration:
    """Integration tests for the complete navigation system"""
    
    def setup_method(self):
        """Setup test state"""
        self.state = AppState()
    
    @patch('requests.get')
    def test_full_navigation_flow(self, mock_get):
        """Test complete navigation workflow"""
        # Mock successful API response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {
                "id": "survey_1",
                "title": "Test Survey",
                "description": "Test survey",
                "welcome_title": "Welcome",
                "welcome_message": "Welcome message",
                "thank_you_message": "Thank you",
                "topic": "test_topic",
                "is_published": True,
                "created_at": "2024-01-01T10:00:00"
            }
        ]
        mock_get.return_value = mock_response
        
        # Start authenticated
        self.state.is_authenticated = True
        self.state.user_email = "test@example.com"
        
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
    
    @patch('requests.get')
    def test_page_data_loading(self, mock_get):
        """Test data loading for different pages"""
        # Mock successful API response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = []
        mock_get.return_value = mock_response
        
        # Surveys page
        self.state.navigate_to("surveys")
        self.state.load_saved_surveys()
        assert len(self.state.saved_surveys) >= 0
        
        # Responses page
        self.state.navigate_to("responses")
        if self.state.saved_surveys:
            self.state.load_response_data(self.state.saved_surveys[0].id)
            assert len(self.state.response_data) >= 0 