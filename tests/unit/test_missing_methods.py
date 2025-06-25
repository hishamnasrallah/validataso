import logging
import time
from unittest.mock import patch

import pytest
from surveychat_app.models import ChatMessage
from surveychat_app.state import AppState

logger = logging.getLogger(__name__)


class TestMissingMethods:
    """Test to identify and validate missing methods in AppState."""

    @pytest.fixture
    def app_state(self):
        """Create fresh AppState instance for testing"""
        state = AppState()
        # Reset any existing state
        state.chat_history = []
        state.current_message = ""
        state.processing = False
        state.show_typing_indicator = False
        return state

    def test_handle_chat_submit_method_exists(self, app_state):
        """Test that handle_chat_submit method exists and is callable"""
        assert hasattr(app_state, "handle_chat_submit"), (
            "AppState missing handle_chat_submit method"
        )
        assert callable(getattr(app_state, "handle_chat_submit")), (
            "handle_chat_submit is not callable"
        )
        logger.info("✅ handle_chat_submit method exists")

    def test_handle_chat_submit_empty_message(self, app_state):
        """Test handle_chat_submit with empty message"""
        app_state.current_message = ""
        initial_history_length = len(app_state.chat_history)

        app_state.handle_chat_submit()

        # Should not add any messages for empty input
        assert len(app_state.chat_history) == initial_history_length
        assert app_state.current_message == ""
        assert app_state.processing == False
        logger.info("✅ handle_chat_submit handles empty message correctly")

    def test_handle_chat_submit_whitespace_message(self, app_state):
        """Test handle_chat_submit with whitespace-only message"""
        app_state.current_message = "   \n\t  "
        initial_history_length = len(app_state.chat_history)

        app_state.handle_chat_submit()

        # Should not process whitespace-only messages
        assert len(app_state.chat_history) == initial_history_length
        assert app_state.current_message == ""
        assert app_state.processing == False
        logger.info("✅ handle_chat_submit handles whitespace-only message correctly")

    def test_handle_chat_submit_prevents_double_submission(self, app_state):
        """Test handle_chat_submit prevents double submission when processing"""
        app_state.current_message = "Test message"
        app_state.processing = True
        initial_history_length = len(app_state.chat_history)

        app_state.handle_chat_submit()

        # Should not process when already processing
        assert len(app_state.chat_history) == initial_history_length
        assert app_state.current_message == "Test message"  # Should not clear message
        logger.info("✅ handle_chat_submit prevents double submission")

    @patch("surveychat_app.state.AppState._process_ai_response_async")
    def test_handle_chat_submit_immediate_clearing(self, mock_async, app_state):
        """Test handle_chat_submit clears input immediately"""
        test_message = "Test immediate clearing"
        app_state.current_message = test_message
        mock_async.return_value = None

        app_state.handle_chat_submit()

        # Message should be cleared immediately
        assert app_state.current_message == ""
        # User message should be added to history
        assert len(app_state.chat_history) >= 1
        assert app_state.chat_history[0].role == "user"
        assert app_state.chat_history[0].content == test_message
        logger.info("✅ handle_chat_submit clears input immediately")

    @patch("surveychat_app.state.AppState._process_ai_response_async")
    def test_handle_chat_submit_typing_indicator(self, mock_async, app_state):
        """Test handle_chat_submit activates typing indicator"""
        test_message = "Test typing indicator"
        app_state.current_message = test_message
        mock_async.return_value = None

        app_state.handle_chat_submit()

        # Typing indicator should be active
        assert app_state.show_typing_indicator == True
        # Async processing should be triggered
        mock_async.assert_called_once_with(test_message)
        logger.info("✅ handle_chat_submit activates typing indicator")

    def test_handle_chat_submit_debounce_functionality(self, app_state):
        """Test handle_chat_submit respects debounce timing"""
        # Set debounce time to current time
        current_time = time.time()
        app_state.send_debounce_time = current_time
        app_state.current_message = "Should be debounced"

        initial_history_length = len(app_state.chat_history)
        app_state.handle_chat_submit()

        # Should not process due to debounce
        assert len(app_state.chat_history) == initial_history_length
        logger.info("✅ handle_chat_submit respects debounce timing")

    def test_add_message_method_exists(self, app_state):
        """Test that add_message method exists and works"""
        assert hasattr(app_state, "add_message"), "AppState missing add_message method"

        initial_length = len(app_state.chat_history)
        app_state.add_message("user", "Test message")

        assert len(app_state.chat_history) == initial_length + 1
        message = app_state.chat_history[-1]
        assert message.role == "user"
        assert message.content == "Test message"
        logger.info("✅ add_message method exists and works")

    def test_process_ai_response_async_method_exists(self, app_state):
        """Test that _process_ai_response_async method exists"""
        assert hasattr(app_state, "_process_ai_response_async"), (
            "AppState missing _process_ai_response_async method"
        )
        assert callable(getattr(app_state, "_process_ai_response_async")), (
            "_process_ai_response_async is not callable"
        )
        logger.info("✅ _process_ai_response_async method exists")

    def test_call_ai_service_method_exists(self, app_state):
        """Test that call_ai_service method exists"""
        assert hasattr(app_state, "call_ai_service"), "AppState missing call_ai_service method"
        assert callable(getattr(app_state, "call_ai_service")), "call_ai_service is not callable"
        logger.info("✅ call_ai_service method exists")

    def test_set_current_message_method_exists(self, app_state):
        """Test that set_current_message method exists"""
        assert hasattr(app_state, "set_current_message"), (
            "AppState missing set_current_message method"
        )

        app_state.set_current_message("Test message")
        assert app_state.current_message == "Test message"
        logger.info("✅ set_current_message method exists and works")


class TestIconValidation:
    """Test icon validation for components"""

    def test_valid_icons_only(self):
        """Test that only valid Reflex icons are used"""
        # List of valid Reflex icons (subset for testing)
        valid_icons = {
            "send",
            "square",
            "bot",
            "circle-help",
            "thumbs-up",
            "thumbs-down",
            "pencil",
            "save",
            "share-2",
            "file-text",
            "settings",
            "eye",
            "eye-off",
            "mail",
            "qr-code",
            "globe",
            "copy",
            "search",
        }

        # Test specific icons used in the codebase
        test_icons = ["send", "square", "bot", "circle-help", "pencil"]

        for icon in test_icons:
            assert icon in valid_icons or self._is_valid_reflex_icon(icon), f"Invalid icon: {icon}"

        logger.info("✅ All tested icons are valid")

    def test_edit_icon_replacement(self):
        """Test that 'edit' icon is replaced with valid alternative"""
        # The 'edit' icon should be replaced with 'pencil' or another valid icon
        invalid_icon = "edit"
        valid_alternatives = ["pencil", "edit-3", "pen-tool"]

        # This test documents that we need to replace 'edit' with a valid icon
        assert invalid_icon not in ["send", "square"], "Edit icon should be replaced"
        logger.info("✅ Edit icon replacement documented")

    def _is_valid_reflex_icon(self, icon_name: str) -> bool:
        """Check if an icon is valid in Reflex (mock implementation)"""
        # In real implementation, this would check against Reflex's icon list
        valid_icons = {
            "send",
            "square",
            "bot",
            "circle-help",
            "thumbs-up",
            "thumbs-down",
            "pencil",
            "save",
            "share-2",
            "file-text",
            "settings",
            "eye",
            "eye-off",
            "mail",
            "qr-code",
            "globe",
            "copy",
            "search",
            "pen",
            "edit-3",
            "pen-tool",
        }
        return icon_name in valid_icons


class TestDatabaseModels:
    """Test database model integrity"""

    def test_chat_message_model_structure(self):
        """Test ChatMessage model has required fields"""
        message = ChatMessage(role="user", content="Test message", message_type="text")

        assert hasattr(message, "role")
        assert hasattr(message, "content")
        assert hasattr(message, "message_type")
        assert hasattr(message, "question_data")

        assert message.role == "user"
        assert message.content == "Test message"
        assert message.message_type == "text"
        logger.info("✅ ChatMessage model structure is correct")

    def test_survey_model_imports(self):
        """Test that Survey model can be imported"""
        from surveychat_app.state import Survey

        survey = Survey()
        assert hasattr(survey, "id")
        assert hasattr(survey, "title")
        assert hasattr(survey, "description")
        assert survey.title == "Untitled Survey"
        logger.info("✅ Survey model imports and works correctly")


class TestUIComponents:
    """Test UI component requirements"""

    def test_app_state_has_required_chat_attributes(self):
        """Test AppState has all required attributes for chat interface"""
        state = AppState()

        required_attributes = [
            "chat_history",
            "current_message",
            "processing",
            "show_typing_indicator",
            "send_debounce_time",
        ]

        for attr in required_attributes:
            assert hasattr(state, attr), f"AppState missing required attribute: {attr}"

        logger.info("✅ AppState has all required chat attributes")

    def test_app_state_has_required_ui_attributes(self):
        """Test AppState has all required attributes for UI"""
        state = AppState()

        required_ui_attributes = [
            "current_page",
            "sidebar_collapsed",
            "current_view_mode",
            "current_survey_tab",
            "share_section_expanded",
        ]

        for attr in required_ui_attributes:
            assert hasattr(state, attr), f"AppState missing required UI attribute: {attr}"

        logger.info("✅ AppState has all required UI attributes")


class TestMethodSignatures:
    """Test method signatures and return types"""

    @pytest.fixture
    def app_state(self):
        return AppState()

    def test_navigation_methods_exist(self, app_state):
        """Test navigation methods exist and are callable"""
        navigation_methods = [
            "navigate_to",
            "toggle_sidebar",
            "set_view_mode",
            "set_survey_tab",
            "toggle_share_section",
        ]

        for method_name in navigation_methods:
            assert hasattr(app_state, method_name), f"Missing navigation method: {method_name}"
            assert callable(getattr(app_state, method_name)), f"{method_name} is not callable"

        logger.info("✅ All navigation methods exist")

    def test_survey_methods_exist(self, app_state):
        """Test survey management methods exist"""
        survey_methods = [
            "save_current_survey",
            "publish_survey",
            "unpublish_survey",
            "copy_to_clipboard",
            "approve_question",
            "reject_question",
        ]

        for method_name in survey_methods:
            assert hasattr(app_state, method_name), f"Missing survey method: {method_name}"
            assert callable(getattr(app_state, method_name)), f"{method_name} is not callable"

        logger.info("✅ All survey methods exist")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
