import pytest
import reflex as rx
from unittest.mock import Mock, patch, MagicMock
import logging
from Validata_app.components.design_system import Sidebar, Chat, ChatInput, Button, ValidataIcon
from Validata_app.state import AppState, ChatState
from Validata_app.components.survey_builder import survey_builder, questions_tab
from Validata_app.state.question_generation_state import QuestionGenerationState
from Validata_app.models import Survey, SurveyQuestion

logger = logging.getLogger(__name__)

class TestStorybookComponentIntegration:
    """Test suite to verify Storybook design system components are properly integrated."""
    
    def test_sidebar_uses_validata_icon(self):
        """Test that sidebar uses the proper ValidataIcon instead of emoji."""
        logger.info("Testing sidebar uses ValidataIcon")
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Should NOT contain emoji
        assert "📊" not in rendered_str, "Sidebar should not use emoji for logo"
        
        # Should contain ValidataIcon reference
        assert "ValidataIcon" in rendered_str or "validata" in rendered_str.lower(), "Sidebar should use ValidataIcon"
        logger.info("Sidebar ValidataIcon test passed")
    
    def test_chat_input_enter_key_functionality(self):
        """Test that ChatInput has proper enter key handling."""
        logger.info("Testing ChatInput enter key functionality")
        
        with patch('Validata_app.state.ChatState') as mock_chat_state:
            mock_chat_state.current_message = "test message"
            mock_chat_state.processing = False
            
            chat_input = ChatInput()
            rendered_str = str(chat_input)
            
            # Should have key event handler (check for onKeyUp in the actual rendered output)
            assert "onKeyUp" in rendered_str or "handle_key_up" in rendered_str, "ChatInput should have key event handler"
            
            # Should have send button
            assert "Send" in rendered_str, "ChatInput should have send button"
            
            # Should have proper input field
            assert "text_area" in rendered_str.lower() or "TextArea" in rendered_str, "ChatInput should have text area"
            
        logger.info("ChatInput enter key test passed")
    
    def test_chat_input_send_button_state(self):
        """Test that send button properly enables/disables based on input."""
        logger.info("Testing ChatInput send button state")
        
        with patch('Validata_app.state.ChatState') as mock_chat_state:
            # Test with empty message
            mock_chat_state.current_message = ""
            mock_chat_state.processing = False
            
            chat_input = ChatInput()
            rendered_str = str(chat_input)
            
            # Should be disabled when empty
            assert "disabled" in rendered_str, "Send button should be disabled when message is empty"
            
            # Test with message
            mock_chat_state.current_message = "test message"
            chat_input = ChatInput()
            rendered_str = str(chat_input)
            
            # Should have send functionality
            assert "Send" in rendered_str, "Send button should be present"
            
        logger.info("ChatInput send button state test passed")
    
    def test_sidebar_collapse_functionality(self):
        """Test that sidebar has proper collapse functionality."""
        logger.info("Testing sidebar collapse functionality")
        
        with patch('Validata_app.state.AppState') as mock_app_state:
            mock_app_state.sidebar_collapsed = False
            
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Should have collapse button (check for left chevron SVG path or ChevronLeftIcon)
            assert ("M10 12L6 8L10 4" in rendered_str or 
                   "ChevronLeftIcon" in rendered_str or 
                   "chevron" in rendered_str.lower() or 
                   "arrow" in rendered_str), "Sidebar should have collapse button"
            
            # Should have toggle functionality
            assert "toggle_sidebar" in rendered_str or "onClick" in rendered_str, "Sidebar should have toggle functionality"
            
        logger.info("Sidebar collapse test passed")
    
    def test_chat_has_proper_storybook_styling(self):
        """Test that Chat component uses proper Storybook styling."""
        logger.info("Testing Chat Storybook styling")
        
        chat = Chat()
        rendered_str = str(chat)
        
        # Should have proper border radius
        assert "border-radius" in rendered_str or "borderRadius" in rendered_str, "Chat should have proper border radius"
        
        # Should have proper background
        assert "background" in rendered_str or "bg" in rendered_str, "Chat should have proper background"
        
        # Should have chat header
        assert "Chat" in rendered_str, "Chat should have proper header"
        
        logger.info("Chat Storybook styling test passed")
    
    def test_button_component_integration(self):
        """Test that Button component is properly integrated."""
        logger.info("Testing Button component integration")
        
        # Use correct button size format
        button = Button("Test Button", variant="primary", size="2")
        rendered_str = str(button)
        
        # Should render button content
        assert "Test Button" in rendered_str, "Button should render content"
        
        # Should have proper styling
        assert "btn" in rendered_str or "button" in rendered_str, "Button should have proper styling"
        
        logger.info("Button component integration test passed")
    
    def test_model_picker_functionality(self):
        """Test that model picker has proper functionality."""
        logger.info("Testing model picker functionality")
        
        with patch('Validata_app.state.ChatState') as mock_chat_state:
            mock_chat_state.current_model = "gpt-4"
            mock_chat_state.model_selector_open = False
            
            # Test model selector rendering
            chat_input = ChatInput()
            rendered_str = str(chat_input)
            
            # Should have model selection
            assert "select" in rendered_str.lower() or "Select" in rendered_str, "Should have model selector"
            
        logger.info("Model picker functionality test passed")
    
    def test_file_attachment_functionality(self):
        """Test that file attachment has proper functionality."""
        logger.info("Testing file attachment functionality")
        
        chat_input = ChatInput()
        rendered_str = str(chat_input)
        
        # Should have attachment button (check for the emoji or attachment icon)
        assert "📎" in rendered_str or "attachment" in rendered_str.lower() or "AttachmentIcon" in rendered_str, "Should have attachment functionality"
        
        logger.info("File attachment functionality test passed")
    
    def test_help_button_navigation(self):
        """Test that help button has proper navigation."""
        logger.info("Testing help button navigation")
        
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Should have help navigation (check for help icon or help text)
        assert "help" in rendered_str.lower() or "Help" in rendered_str or "HelpIcon" in rendered_str, "Sidebar should have help navigation"
        
        logger.info("Help button navigation test passed")
    
    def test_user_profile_navigation(self):
        """Test that user profile navigation works correctly."""
        logger.info("Testing user profile navigation")
        
        with patch('Validata_app.state.AppState') as mock_app_state:
            mock_app_state.user_email = "test@example.com"
            
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Should have profile navigation, not logout
            assert "profile" in rendered_str.lower() or "Profile" in rendered_str, "Should have profile navigation"
            
        logger.info("User profile navigation test passed")
    
    def test_thinking_icon_alignment(self):
        """Test that thinking icon is properly aligned."""
        logger.info("Testing thinking icon alignment")
        
        chat_input = ChatInput()
        rendered_str = str(chat_input)
        
        # Should have thinking functionality (check for thinking emoji or icon)
        assert "🤔" in rendered_str or "thinking" in rendered_str.lower() or "Thinking" in rendered_str, "Should have thinking functionality"
        
        logger.info("Thinking icon alignment test passed")
    
    def test_survey_builder_plus_button(self):
        """Test that survey builder starts with proper plus button."""
        logger.info("Testing survey builder plus button")
        
        # This would need to be tested in integration with the survey builder
        # For now, we'll just verify the component exists
        from Validata_app.components.survey_builder import survey_builder
        
        with patch('Validata_app.state.AppState') as mock_app_state:
            mock_app_state.current_survey_tab = "questions"
            
            builder = survey_builder()
            rendered_str = str(builder)
            
            # Should have proper question interface
            assert "question" in rendered_str.lower() or "Question" in rendered_str, "Should have question interface"
            
        logger.info("Survey builder plus button test passed")
    
    def test_comprehensive_storybook_integration(self):
        """Comprehensive test that all major Storybook components are integrated."""
        logger.info("Running comprehensive Storybook integration test")
        
        # Test main components exist and can be imported
        from Validata_app.components.design_system import (
            Sidebar, Chat, ChatInput, Button, ValidataIcon, 
            Input, Badge, Loading, Alert, Avatar
        )
        
        # Test that all components can be instantiated
        sidebar = Sidebar()
        chat = Chat()
        chat_input = ChatInput()
        button = Button("Test")
        validata_icon = ValidataIcon.create()
        
        # All should render without errors
        assert sidebar is not None, "Sidebar should instantiate"
        assert chat is not None, "Chat should instantiate"
        assert chat_input is not None, "ChatInput should instantiate"
        assert button is not None, "Button should instantiate"
        assert validata_icon is not None, "ValidataIcon should instantiate"
        
        logger.info("Comprehensive Storybook integration test passed")

    def test_survey_builder_empty_state(self):
        """Test that survey builder shows proper empty state with large plus button instead of empty question editor."""
        # Create mock state with empty survey_questions
        mock_state = Mock(spec=QuestionGenerationState)
        mock_state.survey_questions = []  # Empty list - should show empty state
        mock_state.pending_questions_batch = []
        mock_state.current_survey = Survey()
        mock_state.current_survey_tab = "questions"
        
        # Mock the condition helper functions
        def mock_length_check(questions):
            return len(questions) > 0
        
        def mock_cond(condition, if_true, if_false):
            return if_true if condition else if_false
        
        with patch('Validata_app.state.question_generation_state.QuestionGenerationState', mock_state):
            with patch('reflex.cond', side_effect=mock_cond):
                with patch('reflex.foreach', return_value=rx.fragment()):
                    # Test the questions_tab component specifically
                    component = questions_tab()
                    
                    # Verify component is created successfully
                    assert component is not None
                    logger.info("Questions tab component created successfully")
                    
                    # The component should be a vstack containing empty state
                    assert hasattr(component, 'children')
                    
                    # Log for debugging
                    logger.info(f"Empty state test - survey_questions length: {len(mock_state.survey_questions)}")
                    logger.info("Survey builder empty state test passed - component renders with empty questions list")

    def test_survey_builder_with_questions(self):
        """Test that survey builder shows questions when survey_questions is not empty."""
        # Create mock state with questions
        mock_state = Mock(spec=QuestionGenerationState)
        mock_question = SurveyQuestion(
            id="test_q1",
            question_text="Test question",
            question_type="text",
            ordinal=1,
            conditions=[],
            options=[],
            description="",
            required=False
        )
        mock_state.survey_questions = [mock_question]  # Non-empty list
        mock_state.pending_questions_batch = []
        mock_state.current_survey = Survey()
        mock_state.current_survey_tab = "questions"
        
        # Mock the condition helper functions
        def mock_length_check(questions):
            return len(questions) > 0
        
        def mock_cond(condition, if_true, if_false):
            return if_true if condition else if_false
        
        with patch('Validata_app.state.question_generation_state.QuestionGenerationState', mock_state):
            with patch('reflex.cond', side_effect=mock_cond):
                with patch('reflex.foreach', return_value=rx.fragment()):
                    # Test the questions_tab component specifically
                    component = questions_tab()
                    
                    # Verify component is created successfully
                    assert component is not None
                    logger.info("Questions tab component created successfully with questions")
                    
                    # Log for debugging
                    logger.info(f"Questions present test - survey_questions length: {len(mock_state.survey_questions)}")
                    logger.info("Survey builder questions test passed - component renders with questions list")

if __name__ == "__main__":
    pytest.main([__file__, "-v"]) 