import pytest
import reflex as rx
from unittest.mock import Mock, patch, MagicMock
import logging
from Validata_app.components.design_system.sidebar import Sidebar
from Validata_app.state.app_state import AppState
from Validata_app.models.survey import Survey
from datetime import datetime

logger = logging.getLogger(__name__)

class TestSidebarDynamicContent:
    @pytest.fixture
    def mock_app_state(self):
        logger.info("Creating mock AppState for testing")
        mock_state = Mock(spec=AppState)
        mock_state.saved_surveys = []
        mock_state.current_survey_id = None
        mock_state.sidebar_collapsed = False
        mock_state.user_authenticated = True
        mock_state.user_profile = {"name": "Test User", "email": "test@example.com"}
        logger.info(f"Mock AppState created with saved_surveys: {mock_state.saved_surveys}")
        return mock_state

    @pytest.fixture
    def sample_surveys(self):
        logger.info("Creating sample surveys for testing")
        surveys = [
            Survey(id=1, title="Customer Satisfaction Survey", created_at=datetime.now(), status="active"),
            Survey(id=2, title="Employee Feedback Survey", created_at=datetime.now(), status="draft"),
            Survey(id=3, title="Product Review Survey", created_at=datetime.now(), status="completed")
        ]
        logger.info(f"Created {len(surveys)} sample surveys")
        return surveys

    def test_sidebar_displays_dynamic_surveys(self, mock_app_state, sample_surveys):
        logger.info("Testing sidebar displays dynamic surveys from AppState")
        mock_app_state.saved_surveys = sample_surveys
        
        with patch('Validata_app.state.app_state.AppState', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check that dynamic surveys are displayed via foreach loop
            assert "AppState.saved_surveys" in rendered_str, "Should use AppState.saved_surveys for dynamic content"
            assert "foreach" in rendered_str, "Should use foreach to iterate over surveys"
            logger.info("Dynamic survey rendering structure found in sidebar")
            
            # Check that hardcoded items are NOT displayed
            hardcoded_items = ["Demo Project", "Remote survey", "On-site survey"]
            for item in hardcoded_items:
                assert item not in rendered_str, f"Hardcoded item '{item}' should not be displayed"
                logger.info(f"Hardcoded item '{item}' correctly not found in sidebar")

    def test_sidebar_empty_state(self, mock_app_state):
        logger.info("Testing sidebar empty state when no surveys exist")
        mock_app_state.saved_surveys = []
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check empty state message
            assert "No surveys yet" in rendered_str or "Create your first survey" in rendered_str
            logger.info("Empty state message found in sidebar")

    def test_sidebar_survey_count_display(self, mock_app_state, sample_surveys):
        logger.info("Testing sidebar displays correct survey count")
        mock_app_state.saved_surveys = sample_surveys
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check survey count is displayed
            assert str(len(sample_surveys)) in rendered_str
            logger.info(f"Survey count {len(sample_surveys)} found in sidebar")

    def test_sidebar_survey_status_indicators(self, mock_app_state, sample_surveys):
        logger.info("Testing sidebar displays survey status indicators")
        mock_app_state.saved_surveys = sample_surveys
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check status indicators are displayed
            statuses = ["active", "draft", "completed"]
            for status in statuses:
                assert status in rendered_str, f"Status '{status}' should be displayed"
                logger.info(f"Status '{status}' found in sidebar")

    def test_sidebar_create_survey_button_functionality(self, mock_app_state):
        logger.info("Testing create survey button functionality")
        mock_app_state.saved_surveys = []
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check create survey button exists and is clickable
            assert "create_survey" in rendered_str or "Create Survey" in rendered_str
            assert "on_click" in rendered_str or "onClick" in rendered_str
            logger.info("Create survey button found with click handler")

    def test_sidebar_survey_navigation(self, mock_app_state, sample_surveys):
        logger.info("Testing sidebar survey navigation functionality")
        mock_app_state.saved_surveys = sample_surveys
        mock_app_state.current_survey_id = 1
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check navigation handlers exist
            assert "select_survey" in rendered_str or "on_click" in rendered_str
            logger.info("Survey navigation handlers found in sidebar")

    def test_sidebar_user_profile_navigation(self, mock_app_state):
        logger.info("Testing user profile navigation does not logout")
        mock_app_state.user_authenticated = True
        mock_app_state.user_profile = {"name": "Test User", "email": "test@example.com"}
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check profile navigation exists and doesn't contain logout
            assert "profile" in rendered_str.lower() or "Test User" in rendered_str
            assert "logout" not in rendered_str.lower()
            logger.info("User profile navigation found without logout")

    def test_sidebar_active_survey_highlighting(self, mock_app_state, sample_surveys):
        logger.info("Testing active survey highlighting")
        mock_app_state.saved_surveys = sample_surveys
        mock_app_state.current_survey_id = 1
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check active survey is highlighted
            assert "active" in rendered_str.lower() or "selected" in rendered_str.lower()
            logger.info("Active survey highlighting found")

    def test_sidebar_search_functionality(self, mock_app_state, sample_surveys):
        logger.info("Testing sidebar search functionality")
        mock_app_state.saved_surveys = sample_surveys
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check search input exists
            assert "search" in rendered_str.lower() or "filter" in rendered_str.lower()
            logger.info("Search functionality found in sidebar")

    def test_sidebar_recent_surveys_section(self, mock_app_state, sample_surveys):
        logger.info("Testing recent surveys section")
        mock_app_state.saved_surveys = sample_surveys
        
        with patch('Validata_app.components.design_system.sidebar.get_state', return_value=mock_app_state):
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check recent surveys section exists
            assert "recent" in rendered_str.lower() or "latest" in rendered_str.lower()
            logger.info("Recent surveys section found")

class TestSidebarIntegration:
    def test_sidebar_app_state_integration(self):
        logger.info("Testing sidebar integration with AppState")
        with patch('Validata_app.state.app_state.AppState') as mock_state_class:
            mock_state = Mock()
            mock_state.saved_surveys = []
            mock_state_class.return_value = mock_state
            
            sidebar = Sidebar()
            assert sidebar is not None
            logger.info("Sidebar AppState integration test passed")

    def test_sidebar_active_state_updates(self):
        logger.info("Testing sidebar active state updates")
        with patch('Validata_app.components.design_system.sidebar.get_state') as mock_get_state:
            mock_state = Mock()
            mock_state.current_survey_id = 1
            mock_state.saved_surveys = [Mock(id=1, title="Test Survey")]
            mock_get_state.return_value = mock_state
            
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check active state is reflected
            assert "1" in rendered_str or "Test Survey" in rendered_str
            logger.info("Active state updates working correctly")

    def test_sidebar_collapse_functionality(self):
        logger.info("Testing sidebar collapse functionality")
        with patch('Validata_app.components.design_system.sidebar.get_state') as mock_get_state:
            mock_state = Mock()
            mock_state.sidebar_collapsed = True
            mock_get_state.return_value = mock_state
            
            sidebar = Sidebar()
            rendered_str = str(sidebar)
            
            # Check collapse state is handled
            assert "collapsed" in rendered_str.lower() or "hidden" in rendered_str.lower()
            logger.info("Sidebar collapse functionality working")

class TestSidebarStorybook:
    def test_sidebar_storybook_css_classes(self):
        logger.info("Testing sidebar uses correct Storybook CSS classes")
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Check Storybook-specific CSS classes are used
        storybook_classes = [
            "sidebar", "sidebar-item", "sidebar-nav", "sidebar-content",
            "sidebar-header", "sidebar-footer", "sidebar-menu"
        ]
        
        for css_class in storybook_classes:
            assert css_class in rendered_str, f"Storybook CSS class '{css_class}' should be used"
            logger.info(f"Storybook CSS class '{css_class}' found")

    def test_sidebar_storybook_color_scheme(self):
        logger.info("Testing sidebar uses correct Storybook color scheme")
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Check Storybook color variables are used
        color_vars = [
            "--color-primary", "--color-secondary", "--color-background",
            "--color-text", "--color-border", "--color-hover"
        ]
        
        for color_var in color_vars:
            assert color_var in rendered_str, f"Storybook color variable '{color_var}' should be used"
            logger.info(f"Storybook color variable '{color_var}' found")

    def test_sidebar_storybook_typography(self):
        logger.info("Testing sidebar uses correct Storybook typography")
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Check Storybook typography classes are used
        typography_classes = [
            "font-primary", "font-secondary", "text-sm", "text-md", "text-lg",
            "font-weight-normal", "font-weight-bold"
        ]
        
        for typography_class in typography_classes:
            assert typography_class in rendered_str, f"Storybook typography class '{typography_class}' should be used"
            logger.info(f"Storybook typography class '{typography_class}' found")

class TestSidebarAccessibility:
    def test_sidebar_aria_labels(self):
        logger.info("Testing sidebar has proper ARIA labels")
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Check ARIA labels are present
        aria_attributes = [
            "aria-label", "aria-labelledby", "aria-expanded", "aria-current",
            "role", "tabindex"
        ]
        
        for aria_attr in aria_attributes:
            assert aria_attr in rendered_str, f"ARIA attribute '{aria_attr}' should be present"
            logger.info(f"ARIA attribute '{aria_attr}' found")

    def test_sidebar_keyboard_navigation(self):
        logger.info("Testing sidebar keyboard navigation support")
        sidebar = Sidebar()
        rendered_str = str(sidebar)
        
        # Check keyboard navigation attributes
        keyboard_attrs = [
            "tabindex", "on_key_down", "on_key_up", "on_focus", "on_blur"
        ]
        
        for keyboard_attr in keyboard_attrs:
            assert keyboard_attr in rendered_str, f"Keyboard navigation attribute '{keyboard_attr}' should be present"
            logger.info(f"Keyboard navigation attribute '{keyboard_attr}' found")

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"]) 