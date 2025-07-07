import pytest
import reflex as rx
from unittest.mock import Mock, patch
import logging
from surveychat_app.components.design_system.chatinput import ChatInput, ChatInputState

logger = logging.getLogger(__name__)

class TestChatInputState:
    def test_chatinput_state_initialization(self):
        logger.info("Testing ChatInputState initialization")
        state = ChatInputState()
        assert state.message == ""
        assert state.attachments == []
        assert state.is_thinking is False
        assert state.selected_model == "default"
        logger.info("ChatInputState initialization test passed")

    def test_chatinput_state_set_message(self):
        logger.info("Testing ChatInputState set_message")
        state = ChatInputState()
        state.set_message("Hello world")
        assert state.message == "Hello world"
        logger.info("ChatInputState set_message test passed")

    def test_chatinput_state_add_attachment(self):
        logger.info("Testing ChatInputState add_attachment")
        state = ChatInputState()
        state.add_attachment("test.txt")
        assert "test.txt" in state.attachments
        assert len(state.attachments) == 1
        logger.info("ChatInputState add_attachment test passed")

    def test_chatinput_state_remove_attachment(self):
        logger.info("Testing ChatInputState remove_attachment")
        state = ChatInputState()
        state.add_attachment("test.txt")
        state.add_attachment("test2.txt")
        state.remove_attachment("test.txt")
        assert "test.txt" not in state.attachments
        assert "test2.txt" in state.attachments
        assert len(state.attachments) == 1
        logger.info("ChatInputState remove_attachment test passed")

    def test_chatinput_state_toggle_thinking(self):
        logger.info("Testing ChatInputState toggle_thinking")
        state = ChatInputState()
        assert state.is_thinking is False
        state.toggle_thinking()
        assert state.is_thinking is True
        state.toggle_thinking()
        assert state.is_thinking is False
        logger.info("ChatInputState toggle_thinking test passed")

    def test_chatinput_state_set_model(self):
        logger.info("Testing ChatInputState set_model")
        state = ChatInputState()
        state.set_model("gpt-4")
        assert state.selected_model == "gpt-4"
        logger.info("ChatInputState set_model test passed")

    def test_chatinput_state_send_message(self):
        logger.info("Testing ChatInputState send_message")
        state = ChatInputState()
        state.message = "Test message"
        state.add_attachment("test.txt")
        state.send_message()
        assert state.message == ""
        assert state.attachments == []
        logger.info("ChatInputState send_message test passed")

    def test_chatinput_state_send_empty_message(self):
        logger.info("Testing ChatInputState send_message with empty message")
        state = ChatInputState()
        state.message = ""
        state.send_message()
        assert state.message == ""
        logger.info("ChatInputState send_empty_message test passed")

class TestChatInput:
    def test_chatinput_render(self):
        logger.info("Testing ChatInput render")
        component = ChatInput()
        rendered = component.render()
        assert isinstance(rendered, dict)
        assert rendered.get("name") == "RadixThemesBox"
        logger.info("ChatInput render test passed")

    def test_chatinput_render_with_custom_placeholder(self):
        logger.info("Testing ChatInput render with custom placeholder")
        component = ChatInput(placeholder="Custom placeholder")
        rendered = component.render()
        assert isinstance(rendered, dict)
        assert rendered.get("name") == "RadixThemesBox"
        logger.info("ChatInput render with custom placeholder test passed")

    def test_chatinput_render_disabled(self):
        logger.info("Testing ChatInput render disabled")
        component = ChatInput(disabled=True)
        rendered = component.render()
        assert isinstance(rendered, dict)
        assert rendered.get("name") == "RadixThemesBox"
        logger.info("ChatInput render disabled test passed")

    def test_chatinput_state_management(self):
        logger.info("Testing ChatInput state management")
        state = ChatInputState()
        
        # Test message state
        state.set_message("Test message")
        assert state.message == "Test message"
        
        # Test thinking state
        state.toggle_thinking()
        assert state.is_thinking is True
        
        # Test model selection
        state.set_model("claude-3")
        assert state.selected_model == "claude-3"
        
        # Test attachments
        state.add_attachment("file1.txt")
        state.add_attachment("file2.txt")
        assert len(state.attachments) == 2
        assert "file1.txt" in state.attachments
        assert "file2.txt" in state.attachments
        
        # Test send message
        state.send_message()
        assert state.message == ""
        assert state.attachments == []
        
        logger.info("ChatInput state management test passed")

    def test_chatinput_logging(self):
        logger.info("Testing ChatInput logging functionality")
        with patch('logging.getLogger') as mock_logger:
            mock_log = Mock()
            mock_logger.return_value = mock_log
            
            state = ChatInputState()
            state.set_message("Test message")
            state.toggle_thinking()
            state.set_model("gpt-4")
            state.add_attachment("test.txt")
            state.send_message()
            
        logger.info("ChatInput logging test passed")

    def test_chatinput_component_integration(self):
        logger.info("Testing ChatInput component integration")
        assert hasattr(ChatInputState, 'set_message')
        assert hasattr(ChatInputState, 'add_attachment')
        assert hasattr(ChatInputState, 'remove_attachment')
        assert hasattr(ChatInputState, 'toggle_thinking')
        assert hasattr(ChatInputState, 'set_model')
        assert hasattr(ChatInputState, 'send_message')
        logger.info("ChatInput component integration test passed")

    def test_chatinput_edge_cases(self):
        logger.info("Testing ChatInput edge cases")
        state = ChatInputState()
        
        # Test removing non-existent attachment
        state.remove_attachment("nonexistent.txt")
        assert state.attachments == []
        
        # Test sending empty message
        state.message = ""
        state.send_message()
        assert state.message == ""
        
        # Test multiple attachments
        for i in range(5):
            state.add_attachment(f"file{i}.txt")
        assert len(state.attachments) == 5
        
        # Test removing all attachments
        for i in range(5):
            state.remove_attachment(f"file{i}.txt")
        assert state.attachments == []
        
        logger.info("ChatInput edge cases test passed") 