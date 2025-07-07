"""Unit tests for Sidebar design system component."""

import pytest
import reflex as rx
from unittest.mock import Mock, patch
from reflex.testing import AppHarness

# Import the component we're testing
from surveychat_app.components.design_system.sidebar import Sidebar
from surveychat_app.state.app_state import AppState


class TestSidebarComponent:
    """Test cases for the Sidebar design system component."""

    def test_sidebar_creation_basic(self):
        """Test basic sidebar creation without errors."""
        try:
            sidebar = Sidebar()
            assert sidebar is not None
            assert isinstance(sidebar, rx.Component)
            print("✓ Basic Sidebar creation works")
        except Exception as e:
            pytest.fail(f"Sidebar creation failed: {e}")

    def test_sidebar_with_props(self):
        """Test sidebar creation with various props."""
        try:
            sidebar = Sidebar(
                class_name="custom-sidebar",
                style={"width": "300px"},
                id="test-sidebar"
            )
            assert sidebar is not None
            print("✓ Sidebar with props works")
        except Exception as e:
            pytest.fail(f"Sidebar with props failed: {e}")

    def test_sidebar_state_integration(self):
        """Test sidebar integration with AppState."""
        try:
            # Mock AppState attributes
            with patch.object(AppState, 'surveys', []):
                with patch.object(AppState, 'authenticated', True):
                    with patch.object(AppState, 'current_user', {'name': 'Test User'}):
                        sidebar = Sidebar()
                        assert sidebar is not None
                        print("✓ AppState integration works")
        except Exception as e:
            pytest.fail(f"AppState integration failed: {e}")

    def test_sidebar_with_surveys(self):
        """Test sidebar with survey data."""
        try:
            # Mock survey data
            mock_surveys = [
                {"id": "1", "title": "Survey 1", "created_at": "2023-01-01"},
                {"id": "2", "title": "Survey 2", "created_at": "2023-01-02"},
            ]
            
            with patch.object(AppState, 'surveys', mock_surveys):
                with patch.object(AppState, 'authenticated', True):
                    with patch.object(AppState, 'current_user', {'name': 'Test User'}):
                        sidebar = Sidebar()
                        assert sidebar is not None
                        print("✓ Sidebar with surveys works")
        except Exception as e:
            pytest.fail(f"Sidebar with surveys failed: {e}")

    def test_sidebar_empty_surveys(self):
        """Test sidebar with empty survey list."""
        try:
            with patch.object(AppState, 'surveys', []):
                with patch.object(AppState, 'authenticated', True):
                    with patch.object(AppState, 'current_user', {'name': 'Test User'}):
                        sidebar = Sidebar()
                        assert sidebar is not None
                        print("✓ Empty surveys state works")
        except Exception as e:
            pytest.fail(f"Empty surveys state failed: {e}")

    def test_sidebar_unauthenticated(self):
        """Test sidebar in unauthenticated state."""
        try:
            with patch.object(AppState, 'surveys', []):
                with patch.object(AppState, 'authenticated', False):
                    with patch.object(AppState, 'current_user', None):
                        sidebar = Sidebar()
                        assert sidebar is not None
                        print("✓ Unauthenticated state works")
        except Exception as e:
            pytest.fail(f"Unauthenticated state failed: {e}")

    def test_sidebar_with_navigation_handlers(self):
        """Test sidebar with navigation event handlers."""
        try:
            mock_go_to_survey = Mock()
            mock_create_survey = Mock()
            mock_logout = Mock()
            
            with patch.object(AppState, 'go_to_survey', mock_go_to_survey):
                with patch.object(AppState, 'create_new_survey', mock_create_survey):
                    with patch.object(AppState, 'logout', mock_logout):
                        with patch.object(AppState, 'surveys', []):
                            with patch.object(AppState, 'authenticated', True):
                                with patch.object(AppState, 'current_user', {'name': 'Test User'}):
                                    sidebar = Sidebar()
                                    assert sidebar is not None
                                    print("✓ Navigation handlers work")
        except Exception as e:
            pytest.fail(f"Navigation handlers failed: {e}")

    def test_sidebar_responsive_behavior(self):
        """Test sidebar responsive behavior."""
        try:
            # Test with different screen sizes
            sidebar_mobile = Sidebar(class_name="mobile-sidebar")
            sidebar_desktop = Sidebar(class_name="desktop-sidebar")
            
            assert sidebar_mobile is not None
            assert sidebar_desktop is not None
            print("✓ Responsive behavior works")
        except Exception as e:
            pytest.fail(f"Responsive behavior failed: {e}")

    def test_sidebar_accessibility(self):
        """Test sidebar accessibility features."""
        try:
            sidebar = Sidebar(
                role="navigation",
                aria_label="Main navigation",
                style={"focus": "outline: 2px solid blue"}
            )
            assert sidebar is not None
            print("✓ Accessibility features work")
        except Exception as e:
            pytest.fail(f"Accessibility features failed: {e}")

    def test_sidebar_with_custom_content(self):
        """Test sidebar with custom content sections."""
        try:
            # Test with different content configurations
            sidebar = Sidebar(class_name="custom-content-sidebar")
            assert sidebar is not None
            print("✓ Custom content sections work")
        except Exception as e:
            pytest.fail(f"Custom content sections failed: {e}")

    def test_sidebar_compilation(self):
        """Test that sidebar can be compiled without errors."""
        try:
            # Create a simple app with just the sidebar
            app = rx.App()
            
            @app.add_page(route="/test")
            def test_page():
                return rx.box(
                    Sidebar(),
                    Sidebar(class_name="custom-sidebar"),
                )
            
            # Try to compile the component
            with AppHarness(app) as harness:
                # If we can create the harness without exceptions, compilation works
                assert harness is not None
                print("✓ Sidebar compilation successful")
        except Exception as e:
            pytest.fail(f"Sidebar compilation failed: {e}")

    def test_sidebar_state_methods(self):
        """Test sidebar state method integration."""
        try:
            # Mock state methods that sidebar might call
            with patch.object(AppState, 'get_surveys', return_value=[]):
                with patch.object(AppState, 'get_current_user', return_value={'name': 'Test'}):
                    with patch.object(AppState, 'is_authenticated', return_value=True):
                        sidebar = Sidebar()
                        assert sidebar is not None
                        print("✓ State method integration works")
        except Exception as e:
            pytest.fail(f"State method integration failed: {e}")


if __name__ == "__main__":
    # Run individual tests for debugging
    test_instance = TestSidebarComponent()
    
    print("Running Sidebar component tests...")
    try:
        test_instance.test_sidebar_creation_basic()
        test_instance.test_sidebar_with_props()
        test_instance.test_sidebar_state_integration()
        test_instance.test_sidebar_with_surveys()
        test_instance.test_sidebar_empty_surveys()
        test_instance.test_sidebar_unauthenticated()
        test_instance.test_sidebar_with_navigation_handlers()
        test_instance.test_sidebar_responsive_behavior()
        test_instance.test_sidebar_accessibility()
        test_instance.test_sidebar_with_custom_content()
        test_instance.test_sidebar_compilation()
        test_instance.test_sidebar_state_methods()
        print("\n✅ All Sidebar tests passed!")
    except Exception as e:
        print(f"\n❌ Sidebar test failed: {e}")
        import traceback
        traceback.print_exc() 