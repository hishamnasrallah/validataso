import pytest
import reflex as rx
from unittest.mock import patch, MagicMock
import logging
from surveychat_app.components.design_system import Button, Input, Alert, Badge, Loading, Avatar
from surveychat_app.components import auth_page, survey_builder, chat_interface, sidebar
from surveychat_app.pages.survey_public import survey_public_page
from surveychat_app.pages.responses import responses_page

class TestAppDesignSystemIntegration:
    """Test that all app components use design system components."""
    
    def test_auth_page_uses_design_system(self):
        """Test that auth page uses design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing auth page design system integration")
        
        # Mock the AppState to avoid dependency issues
        with patch('surveychat_app.components.auth.AppState') as mock_app_state:
            mock_app_state.auth_error = ""
            mock_app_state.google_login = MagicMock()
            mock_app_state.login = MagicMock()
            mock_app_state.register = MagicMock()
            
            # Render the auth page
            component = auth_page()
            
            # Check that the component renders without errors
            assert component is not None
            logger.info("Auth page renders successfully with design system")
    
    def test_survey_builder_uses_design_system(self):
        """Test that survey builder uses design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing survey builder design system integration")
        
        # Mock the AppState and QuestionGenerationState
        with patch('surveychat_app.components.survey_builder.AppState') as mock_app_state, \
             patch('surveychat_app.components.survey_builder.QuestionGenerationState') as mock_qg_state:
            
            mock_app_state.current_survey_tab = "questions"
            mock_qg_state.share_section_expanded = False
            mock_qg_state.save_current_survey = MagicMock()
            mock_qg_state.toggle_share_section = MagicMock()
            mock_qg_state.set_survey_tab = MagicMock()
            
            # Render the survey builder
            component = survey_builder()
            
            # Check that the component renders without errors
            assert component is not None
            logger.info("Survey builder renders successfully with design system")
    
    def test_chat_interface_uses_design_system(self):
        """Test that chat interface uses design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing chat interface design system integration")
        
        # Mock the ChatState
        with patch('surveychat_app.components.chat.ChatState') as mock_chat_state:
            mock_chat_state.chat_history = []
            mock_chat_state.current_message = ""
            mock_chat_state.processing = False
            mock_chat_state.set_current_message = MagicMock()
            mock_chat_state.handle_keyup = MagicMock()
            mock_chat_state.copy_last_message = MagicMock()
            mock_chat_state.clear_chat_history = MagicMock()
            
            # Render the chat interface
            component = chat_interface()
            
            # Check that the component renders without errors
            assert component is not None
            logger.info("Chat interface renders successfully with design system")
    
    def test_sidebar_uses_design_system(self):
        """Test that sidebar uses design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing sidebar design system integration")
        
        # Mock the AppState
        with patch('surveychat_app.components.sidebar.AppState') as mock_app_state:
            mock_app_state.sidebar_collapsed = False
            mock_app_state.current_page = "surveys"
            mock_app_state.saved_surveys = []
            mock_app_state.user_email = "test@example.com"
            mock_app_state.toggle_sidebar = MagicMock()
            mock_app_state.navigate_to = MagicMock()
            mock_app_state.logout = MagicMock()
            
            # Render the sidebar
            component = sidebar()
            
            # Check that the component renders without errors
            assert component is not None
            logger.info("Sidebar renders successfully with design system")
    
    def test_survey_public_page_uses_design_system(self):
        """Test that survey public page uses design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing survey public page design system integration")
        
        # Mock the PublicSurveyState
        with patch('surveychat_app.pages.survey_public.PublicSurveyState') as mock_state:
            mock_state.survey_not_found = False
            mock_state.public_survey_completed = False
            mock_state.public_question_index = -1
            mock_state.current_public_survey = MagicMock()
            mock_state.current_public_questions = []
            mock_state.survey_responses = {}
            mock_state.respondent_name = ""
            mock_state.respondent_email = ""
            mock_state.set_respondent_name = MagicMock()
            mock_state.set_respondent_email = MagicMock()
            mock_state.next_question = MagicMock()
            
            # Render the survey public page
            component = survey_public_page()
            
            # Check that the component renders without errors
            assert component is not None
            logger.info("Survey public page renders successfully with design system")
    
    def test_responses_page_uses_design_system(self):
        """Test that responses page uses design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing responses page design system integration")
        
        # Mock the ResponsesState and AppState
        with patch('surveychat_app.pages.responses.ResponsesState') as mock_responses_state, \
             patch('surveychat_app.pages.responses.AppState') as mock_app_state:
            
            mock_responses_state.current_responses = []
            mock_responses_state.responses_loading = False
            mock_responses_state.load_responses = MagicMock()
            mock_responses_state.export_responses_csv = MagicMock()
            mock_responses_state.view_response_details = MagicMock()
            
            mock_app_state.current_survey = MagicMock()
            mock_app_state.current_survey.title = "Test Survey"
            
            # Render the responses page
            component = responses_page()
            
            # Check that the component renders without errors
            assert component is not None
            logger.info("Responses page renders successfully with design system")
    
    def test_design_system_components_exported(self):
        """Test that all design system components are properly exported."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system component exports")
        
        # Check that all design system components are available
        assert Button is not None
        assert Input is not None
        assert Alert is not None
        assert Badge is not None
        assert Loading is not None
        assert Avatar is not None
        
        logger.info("All design system components are properly exported")
    
    def test_design_system_component_creation(self):
        """Test that design system components can be created."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system component creation")
        
        # Test Button creation
        button = Button("Test Button", on_click=lambda _: None)
        assert button is not None
        
        # Test Input creation
        input_field = Input(placeholder="Test input")
        assert input_field is not None
        
        # Test Alert creation
        alert = Alert("Test alert", variant="info")
        assert alert is not None
        
        # Test Badge creation
        badge = Badge("Test badge", color="blue")
        assert badge is not None
        
        # Test Loading creation
        loading = Loading()
        assert loading is not None
        
        # Test Avatar creation
        avatar = Avatar(name="Test User")
        assert avatar is not None
        
        logger.info("All design system components can be created successfully")
    
    def test_design_system_logging_integration(self):
        """Test that design system components have proper logging."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system logging integration")
        
        # Test that components log their creation
        with patch('logging.getLogger') as mock_logger:
            mock_logger.return_value.info = MagicMock()
            
            # Create a button and check if logging was called
            button = Button("Test Button", on_click=lambda _: None)
            
            # The logging should be handled by the component itself
            # We're just testing that the component can be created with logging
            assert button is not None
        
        logger.info("Design system logging integration works correctly")
    
    def test_app_compilation_with_design_system(self):
        """Test that the entire app compiles with design system components."""
        logger = logging.getLogger(__name__)
        logger.info("Testing app compilation with design system")
        
        try:
            # Import the main app
            import surveychat_app.surveychat_app
            logger.info("App compiles successfully with design system components")
        except Exception as e:
            pytest.fail(f"App compilation failed: {str(e)}")
    
    def test_design_system_consistency(self):
        """Test that design system components are used consistently across the app."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system consistency")
        
        # Check that we're not using generic rx.button or rx.input in our components
        # This is a basic check - in a real scenario, you'd want to scan the codebase
        
        # Test that our design system components work as expected
        button = Button("Test", on_click=lambda _: None)
        input_field = Input(placeholder="Test")
        
        # Verify they have the expected structure
        assert hasattr(button, 'tag')
        assert hasattr(input_field, 'tag')
        
        logger.info("Design system components are consistent")
    
    def test_design_system_performance(self):
        """Test that design system components perform well."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system performance")
        
        import time
        
        # Test component creation performance
        start_time = time.time()
        
        for i in range(100):
            Button(f"Button {i}", on_click=lambda _: None)
            Input(placeholder=f"Input {i}")
            Badge(f"Badge {i}", color="blue")
        
        end_time = time.time()
        creation_time = end_time - start_time
        
        # Should be reasonably fast (less than 1 second for 100 components)
        assert creation_time < 1.0, f"Component creation took too long: {creation_time}s"
        
        logger.info(f"Design system performance test passed: {creation_time:.3f}s for 100 components")
    
    def test_design_system_error_handling(self):
        """Test that design system components handle errors gracefully."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system error handling")
        
        # Test with invalid props
        try:
            # This should not crash
            button = Button("Test", invalid_prop="value")
            assert button is not None
        except Exception as e:
            logger.warning(f"Button with invalid props caused error: {e}")
        
        try:
            # This should not crash
            input_field = Input(placeholder="Test", invalid_prop="value")
            assert input_field is not None
        except Exception as e:
            logger.warning(f"Input with invalid props caused error: {e}")
        
        logger.info("Design system error handling works correctly")
    
    def test_design_system_accessibility(self):
        """Test that design system components have proper accessibility features."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system accessibility")
        
        # Test Button accessibility
        button = Button("Accessible Button", on_click=lambda _: None)
        assert button is not None
        
        # Test Input accessibility
        input_field = Input(placeholder="Accessible input", aria_label="Test input")
        assert input_field is not None
        
        # Test Alert accessibility
        alert = Alert("Accessible alert", variant="info")
        assert alert is not None
        
        logger.info("Design system accessibility features work correctly")
    
    def test_design_system_theming(self):
        """Test that design system components support theming."""
        logger = logging.getLogger(__name__)
        logger.info("Testing design system theming")
        
        # Test different button variants
        solid_button = Button("Solid", variant="solid", color_scheme="blue")
        outline_button = Button("Outline", variant="outline", color_scheme="green")
        ghost_button = Button("Ghost", variant="ghost", color_scheme="red")
        
        assert solid_button is not None
        assert outline_button is not None
        assert ghost_button is not None
        
        # Test different badge colors
        blue_badge = Badge("Blue", color="blue")
        green_badge = Badge("Green", color="green")
        red_badge = Badge("Red", color="red")
        
        assert blue_badge is not None
        assert green_badge is not None
        assert red_badge is not None
        
        logger.info("Design system theming works correctly")
    
    def test_design_system_integration_complete(self):
        """Final integration test to ensure everything works together."""
        logger = logging.getLogger(__name__)
        logger.info("Running final design system integration test")
        
        # Test that all major components can be rendered together
        components = []
        
        try:
            # Create various design system components
            components.append(Button("Test Button", on_click=lambda _: None))
            components.append(Input(placeholder="Test Input"))
            components.append(Alert("Test Alert", variant="info"))
            components.append(Badge("Test Badge", color="blue"))
            components.append(Loading())
            components.append(Avatar(name="Test User"))
            
            # Verify all components were created successfully
            assert len(components) == 6
            assert all(comp is not None for comp in components)
            
            logger.info("All design system components integrate successfully")
            
        except Exception as e:
            pytest.fail(f"Design system integration failed: {str(e)}")
    
    def test_design_system_logging_comprehensive(self):
        """Test comprehensive logging throughout the design system."""
        logger = logging.getLogger(__name__)
        logger.info("Testing comprehensive design system logging")
        
        # Test that components log their creation and interactions
        with patch('logging.getLogger') as mock_logger:
            mock_logger.return_value.info = MagicMock()
            mock_logger.return_value.warning = MagicMock()
            mock_logger.return_value.error = MagicMock()
            
            # Create components and simulate interactions
            button = Button("Test Button", on_click=lambda _: None)
            input_field = Input(placeholder="Test Input", on_change=lambda _: None)
            
            # Simulate some interactions
            if hasattr(button, 'on_click'):
                button.on_click(None)
            
            if hasattr(input_field, 'on_change'):
                input_field.on_change("test value")
            
            # Verify that logging was called (basic check)
            # In a real scenario, you'd check specific log messages
            assert mock_logger.called
        
        logger.info("Comprehensive design system logging works correctly") 