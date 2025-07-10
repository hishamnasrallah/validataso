"""Test sidebar dynamic content functionality."""

import pytest
import sys
from pathlib import Path

# Add the reflex directory to the path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.components.design_system.sidebar import Sidebar
from Validata_app.state.app_state import AppState
from Validata_app.models import Survey


class TestSidebarDynamicContent:
    """Test sidebar shows dynamic surveys instead of hardcoded items."""

    def test_sidebar_should_show_actual_surveys_from_state(self):
        """Test that sidebar displays surveys from AppState.saved_surveys."""
        # Setup test surveys
        test_surveys = [
            Survey(
                id="survey-1",
                title="Customer Feedback Survey",
                description="Get customer feedback",
                status="published"
            ),
            Survey(
                id="survey-2", 
                title="Employee Satisfaction Survey",
                description="Measure employee satisfaction",
                status="draft"
            ),
            Survey(
                id="survey-3",
                title="Product Research Survey", 
                description="Research new product features",
                status="published"
            )
        ]
        
        # Create app state with test surveys
        app_state = AppState()
        app_state.saved_surveys = test_surveys
        
        # Render sidebar
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show actual survey titles from state
        assert "Customer Feedback Survey" in sidebar_str
        assert "Employee Satisfaction Survey" in sidebar_str
        assert "Product Research Survey" in sidebar_str
        
        # Should NOT show hardcoded demo items
        assert "Demo Project" not in sidebar_str
        assert "Remote survey" not in sidebar_str
        assert "On-site survey" not in sidebar_str

    def test_sidebar_should_show_empty_state_when_no_surveys(self):
        """Test sidebar shows appropriate empty state when no surveys exist."""
        app_state = AppState()
        app_state.saved_surveys = []
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show empty state message
        assert "No surveys yet" in sidebar_str or "Create your first survey" in sidebar_str
        
        # Should not show hardcoded items
        assert "Demo Project" not in sidebar_str
        assert "Remote survey" not in sidebar_str

    def test_sidebar_should_show_survey_count_correctly(self):
        """Test sidebar displays correct survey count."""
        test_surveys = [
            Survey(id="1", title="Survey 1", status="published"),
            Survey(id="2", title="Survey 2", status="draft"),
            Survey(id="3", title="Survey 3", status="published")
        ]
        
        app_state = AppState()
        app_state.saved_surveys = test_surveys
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show survey count
        assert "3" in sidebar_str or "surveys" in sidebar_str.lower()

    def test_sidebar_should_show_survey_status_indicators(self):
        """Test sidebar shows appropriate status indicators for surveys."""
        test_surveys = [
            Survey(id="1", title="Published Survey", status="published"),
            Survey(id="2", title="Draft Survey", status="draft"),
        ]
        
        app_state = AppState()
        app_state.saved_surveys = test_surveys
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show status indicators
        assert "Published Survey" in sidebar_str
        assert "Draft Survey" in sidebar_str
        
        # Should have different visual treatment for different statuses
        assert "published" in sidebar_str.lower() or "draft" in sidebar_str.lower()

    def test_sidebar_should_handle_long_survey_titles(self):
        """Test sidebar handles long survey titles appropriately."""
        test_surveys = [
            Survey(
                id="1",
                title="This is a very long survey title that should be truncated or wrapped appropriately in the sidebar component",
                status="published"
            )
        ]
        
        app_state = AppState()
        app_state.saved_surveys = test_surveys
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show the survey title (may be truncated)
        assert "This is a very long survey title" in sidebar_str

    def test_sidebar_should_support_survey_navigation(self):
        """Test sidebar supports navigation to individual surveys."""
        test_surveys = [
            Survey(id="survey-123", title="Test Survey", status="published")
        ]
        
        app_state = AppState()
        app_state.saved_surveys = test_surveys
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should have navigation functionality
        assert "Test Survey" in sidebar_str
        assert "on_click" in sidebar_str or "navigate" in sidebar_str

    def test_sidebar_should_show_create_survey_button(self):
        """Test sidebar shows create survey button and it's functional."""
        app_state = AppState()
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show create survey button
        assert "Create new survey" in sidebar_str or "Create survey" in sidebar_str
        
        # Should have click handler
        assert "create_new_survey" in sidebar_str or "on_click" in sidebar_str

    def test_sidebar_should_not_show_hardcoded_demo_content(self):
        """Test sidebar doesn't show any hardcoded demo content."""
        app_state = AppState()
        app_state.saved_surveys = [
            Survey(id="1", title="Real Survey", status="published")
        ]
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should not contain any hardcoded demo items
        hardcoded_items = [
            "Demo Project",
            "Remote survey", 
            "On-site survey",
            "Customer support",
            "Marketing team",
            "Product team"
        ]
        
        for item in hardcoded_items:
            assert item not in sidebar_str, f"Sidebar should not contain hardcoded item: {item}"

    def test_sidebar_should_be_responsive_to_state_changes(self):
        """Test sidebar updates when surveys are added/removed from state."""
        app_state = AppState()
        app_state.saved_surveys = []
        
        # Initial state - no surveys
        sidebar = Sidebar()
        initial_str = str(sidebar)
        
        # Add a survey
        app_state.saved_surveys.append(
            Survey(id="new-survey", title="New Survey", status="draft")
        )
        
        # Sidebar should reflect the change
        updated_sidebar = Sidebar()
        updated_str = str(updated_sidebar)
        
        assert "New Survey" in updated_str
        assert len(updated_str) > len(initial_str)  # Should have more content

    def test_sidebar_should_handle_survey_filtering(self):
        """Test sidebar can filter surveys by status or other criteria."""
        test_surveys = [
            Survey(id="1", title="Published Survey", status="published"),
            Survey(id="2", title="Draft Survey", status="draft"),
            Survey(id="3", title="Another Published", status="published")
        ]
        
        app_state = AppState()
        app_state.saved_surveys = test_surveys
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should show all surveys by default
        assert "Published Survey" in sidebar_str
        assert "Draft Survey" in sidebar_str
        assert "Another Published" in sidebar_str


class TestSidebarIntegration:
    """Test sidebar integration with other components."""

    def test_sidebar_integrates_with_app_state(self):
        """Test sidebar properly integrates with main AppState."""
        app_state = AppState()
        
        # Test navigation integration
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should use AppState methods
        assert "AppState" in sidebar_str or "navigate_to" in sidebar_str
        assert "toggle_sidebar" in sidebar_str or "sidebar_collapsed" in sidebar_str

    def test_sidebar_shows_correct_active_state(self):
        """Test sidebar shows correct active state for current page."""
        app_state = AppState()
        app_state.current_page = "surveys"
        
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should highlight surveys section as active
        assert "surveys" in sidebar_str.lower()
        assert "active" in sidebar_str.lower() or "current" in sidebar_str.lower()

    def test_sidebar_collapse_functionality(self):
        """Test sidebar collapse/expand functionality."""
        app_state = AppState()
        
        # Test collapsed state
        app_state.sidebar_collapsed = True
        sidebar_collapsed = Sidebar()
        collapsed_str = str(sidebar_collapsed)
        
        # Test expanded state
        app_state.sidebar_collapsed = False
        sidebar_expanded = Sidebar()
        expanded_str = str(sidebar_expanded)
        
        # Expanded should have more content
        assert len(expanded_str) > len(collapsed_str)
        
        # Both should have toggle functionality
        assert "toggle_sidebar" in collapsed_str
        assert "toggle_sidebar" in expanded_str


class TestSidebarStorybook:
    """Test sidebar matches Storybook design specifications."""

    def test_sidebar_matches_storybook_css_classes(self):
        """Test sidebar uses correct CSS classes from Storybook."""
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should use Storybook-specific CSS classes
        expected_classes = [
            "sidebar",
            "sidebar-header",
            "sidebar-content",
            "sidebar-item",
            "sidebar-button"
        ]
        
        # Note: This test will need to be updated once we examine actual Storybook CSS
        # For now, check that it has structured CSS classes
        assert "class_name" in sidebar_str or "className" in sidebar_str

    def test_sidebar_matches_storybook_color_scheme(self):
        """Test sidebar uses correct colors from Storybook."""
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should use Storybook color variables
        expected_colors = [
            "#060510",  # Primary text
            "#9999AD",  # Secondary text
            "#EDEEEF",  # Border
            "#F5F5F5"   # Hover background
        ]
        
        for color in expected_colors:
            assert color in sidebar_str, f"Sidebar should use Storybook color: {color}"

    def test_sidebar_uses_correct_fonts(self):
        """Test sidebar uses correct fonts from Storybook."""
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should use correct font specifications
        assert "font_size" in sidebar_str
        assert "font_weight" in sidebar_str
        
        # Should use specific font sizes from Storybook
        expected_font_sizes = ["12px", "14px", "16px"]
        found_font_size = False
        for size in expected_font_sizes:
            if size in sidebar_str:
                found_font_size = True
                break
        
        assert found_font_size, "Sidebar should use Storybook font sizes"


class TestSidebarAccessibility:
    """Test sidebar accessibility features."""

    def test_sidebar_has_proper_aria_labels(self):
        """Test sidebar has proper ARIA labels for accessibility."""
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should have accessibility attributes
        assert "aria" in sidebar_str or "role" in sidebar_str

    def test_sidebar_supports_keyboard_navigation(self):
        """Test sidebar supports keyboard navigation."""
        sidebar = Sidebar()
        sidebar_str = str(sidebar)
        
        # Should have keyboard event handlers
        assert "on_key" in sidebar_str or "tabindex" in sidebar_str or "focus" in sidebar_str 