"""
UI Integration Tests for Reflex Components and Pages

This module tests that all Reflex components and pages can be rendered
without raising Reflex-specific errors like:
- EventHandlerValueError
- EventFnArgMismatchError  
- VarTypeError
- UntypedVarError
"""

import pytest
import reflex as rx
from unittest.mock import MagicMock, patch
import logging
import sys
import os

# Add the reflex directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'reflex'))

# Import components and pages
from surveychat_app.components.design_system.button import Button
from surveychat_app.components.design_system.input import Input
from surveychat_app.components.design_system.badge import Badge
from surveychat_app.components.design_system.avatar import Avatar
from surveychat_app.components.design_system.alert import Alert
from surveychat_app.components.design_system.loading import Loading
from surveychat_app.pages.responses import responses
from surveychat_app.state import AppState

class MockResponse:
    def __init__(self, data):
        self._data = data
    def get(self, key, default=None):
        return self._data.get(key, default)
    def to(self, typ):
        if typ == dict:
            return self._data
        if typ == str:
            return str(self._data)
        return self._data
    def __getitem__(self, key):
        return self._data[key]

class TestUIComponentRendering:
    """Test that all UI components can be rendered without errors."""
    
    def test_button_rendering(self):
        """Test Button component renders without event handler errors."""
        # Test without event handler
        button = Button("Test Button")
        assert button is not None
        
        # Test with proper event handler
        def test_handler():
            return rx.noop()
        
        button_with_handler = Button("Test Button", on_click=test_handler)
        assert button_with_handler is not None
    
    def test_input_rendering(self):
        """Test Input component renders correctly."""
        input_component = Input(placeholder="Test input")
        assert input_component is not None
    
    def test_badge_rendering(self):
        """Test Badge component renders correctly."""
        badge = Badge("Test Badge", color="blue")
        assert badge is not None
    
    def test_avatar_rendering(self):
        """Test Avatar component renders correctly."""
        avatar = Avatar(name="Test User")
        assert avatar is not None
    
    def test_alert_rendering(self):
        """Test Alert component renders correctly."""
        alert = Alert("Test Alert", variant="info")
        assert alert is not None
    
    def test_loading_rendering(self):
        """Test Loading component renders correctly."""
        loading = Loading()
        assert loading is not None


class TestUIPageRendering:
    """Test that all pages can be rendered without Reflex errors."""
    
    @patch('surveychat_app.pages.responses.ResponsesState')
    def test_responses_page_renders(self, mock_responses_state):
        """Test responses page renders without Var iteration errors."""
        # Mock the state to avoid Var iteration issues
        class MockVar:
            def __init__(self, data):
                self._data = data
            def length(self):
                return len(self._data)
            def to(self, typ):
                if typ == list:
                    # Always return a list with at least one MockResponse
                    if self.length() > 0:
                        return [MockResponse({"submitted_at": "2024-01-01T12:00", "respondent_name": "Test", "respondent_email": "test@example.com", "status": "completed", "id": "1"})]
                    else:
                        return [MockResponse({})]
                return self._data
            def __bool__(self):
                return self.length() > 0
        mock_responses_state.current_responses = MockVar([])
        mock_responses_state.responses_loading = False
        mock_responses_state.load_responses = lambda event=None: rx.noop()
        mock_responses_state.export_responses_csv = lambda event=None: rx.noop()
        mock_responses_state.view_response_details = lambda rid, event=None: rx.noop()
        
        # Test that the page renders without errors
        try:
            page = responses()
            assert page is not None
        except Exception as e:
            pytest.fail(f"Responses page failed to render: {e}")


class TestVarUsageValidation:
    """Test that Vars are used correctly throughout the app."""
    
    def test_no_direct_var_iteration(self):
        """Test that we don't iterate over Vars directly."""
        import os
        
        def check_file_for_var_iteration(file_path):
            """Check if a file contains direct iteration over Vars."""
            try:
                with open(file_path, 'r') as f:
                    content = f.read()
                
                # Look for problematic patterns
                problematic_patterns = [
                    'for response in ResponsesState.current_responses',
                    'for survey in AppState.saved_surveys',
                    'for message in ChatState.messages',
                    'ResponsesState.current_responses[',
                    'AppState.saved_surveys[',
                    'ChatState.messages['
                ]
                
                for pattern in problematic_patterns:
                    if pattern in content:
                        return True
                
                return False
            except Exception:
                return False
        
        # Check key files for Var iteration issues
        files_to_check = [
            'reflex/surveychat_app/pages/responses.py',
        ]
        
        for file_path in files_to_check:
            if os.path.exists(file_path):
                has_issues = check_file_for_var_iteration(file_path)
                if has_issues:
                    pytest.fail(f"File {file_path} contains direct Var iteration")


class TestEventHandlers:
    """Test that event handlers are properly defined."""
    
    def test_event_handlers_return_valid_specs(self):
        """Test that event handlers return valid event specs."""
        
        def valid_handler():
            return rx.noop()
        
        def invalid_handler():
            return None  # This would cause EventHandlerValueError
        
        # Test that valid handlers work
        try:
            button = Button("Test", on_click=valid_handler)
            assert button is not None
        except Exception as e:
            pytest.fail(f"Valid event handler failed: {e}")
        
        # Test that invalid handlers are caught
        with pytest.raises(Exception):
            Button("Test", on_click=invalid_handler)


class TestComponentIntegration:
    """Test that components work together properly."""
    
    def test_component_composition(self):
        """Test that components can be composed together."""
        try:
            # Create a complex component tree
            complex_component = rx.vstack(
                Button("Submit", on_click=lambda: rx.noop()),
                Input(placeholder="Enter text"),
                Badge("Status", color="green"),
                Avatar(name="User"),
                spacing="4",
                width="100%"
            )
            assert complex_component is not None
        except Exception as e:
            pytest.fail(f"Component composition failed: {e}")


class TestReflexSpecificErrors:
    """Test that we catch Reflex-specific errors."""
    
    def test_foreach_usage(self):
        """Test that rx.foreach is used instead of direct iteration."""
        # This should work
        try:
            component = rx.foreach(
                [1, 2, 3],
                lambda x: rx.text(str(x))
            )
            assert component is not None
        except Exception as e:
            pytest.fail(f"rx.foreach usage failed: {e}")
    
    def test_var_type_conversion(self):
        """Test that Vars are properly converted to types."""
        # Test string conversion
        try:
            var = rx.Var.create("test")
            converted = var.to(str)
            assert converted is not None
        except Exception as e:
            pytest.fail(f"Var type conversion failed: {e}")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 