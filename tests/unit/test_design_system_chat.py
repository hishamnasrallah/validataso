"""Unit tests for Chat design system component."""

import pytest
import reflex as rx
from unittest.mock import Mock, patch
from reflex.testing import AppHarness

# Import the component we're testing
from surveychat_app.components.design_system.chat import (
    Chat,
    get_chat_message,
)
from surveychat_app.models.chat_message import ChatMessage
from surveychat_app.state.chat_state import ChatState


class TestChatComponent:
    """Test cases for the Chat design system component."""

    def test_chat_creation_basic(self):
        """Test basic chat component creation without errors."""
        try:
            chat = Chat()
            assert chat is not None
            assert isinstance(chat, rx.Component)
            print("✓ Basic Chat creation works")
        except Exception as e:
            pytest.fail(f"Chat creation failed: {e}")

    def test_chat_with_messages(self):
        """Test chat creation with messages parameter."""
        try:
            mock_messages = []
            chat = Chat(messages=mock_messages)
            assert chat is not None
            print("✓ Chat with messages parameter works")
        except Exception as e:
            pytest.fail(f"Chat with messages failed: {e}")

    def test_chat_with_custom_class(self):
        """Test chat creation with custom class name."""
        try:
            chat = Chat(class_name="custom-chat-class")
            assert chat is not None
            print("✓ Chat with custom class works")
        except Exception as e:
            pytest.fail(f"Chat with custom class failed: {e}")

    def test_get_chat_message_user(self):
        """Test chat message rendering for user messages."""
        try:
            # Create a mock user message
            user_message = Mock(spec=ChatMessage)
            user_message.role = "user"
            user_message.content = "Hello, this is a test message"
            
            message_component = get_chat_message(user_message)
            assert message_component is not None
            print("✓ User message rendering works")
        except Exception as e:
            pytest.fail(f"User message rendering failed: {e}")

    def test_get_chat_message_assistant(self):
        """Test chat message rendering for assistant messages."""
        try:
            # Create a mock assistant message
            assistant_message = Mock(spec=ChatMessage)
            assistant_message.role = "assistant"
            assistant_message.content = "Hello, this is an assistant response"
            
            message_component = get_chat_message(assistant_message)
            assert message_component is not None
            print("✓ Assistant message rendering works")
        except Exception as e:
            pytest.fail(f"Assistant message rendering failed: {e}")

    def test_chat_state_integration(self):
        """Test chat component integration with ChatState."""
        try:
            # Mock ChatState attributes
            with patch.object(ChatState, 'chat_history', []):
                with patch.object(ChatState, 'current_message', ""):
                    with patch.object(ChatState, 'processing', False):
                        chat = Chat()
                        assert chat is not None
                        print("✓ ChatState integration works")
        except Exception as e:
            pytest.fail(f"ChatState integration failed: {e}")

    def test_chat_empty_state(self):
        """Test chat component empty state rendering."""
        try:
            # Mock empty chat history
            with patch.object(ChatState, 'chat_history', []):
                with patch.object(ChatState, 'current_message', ""):
                    with patch.object(ChatState, 'processing', False):
                        chat = Chat()
                        assert chat is not None
                        print("✓ Empty state rendering works")
        except Exception as e:
            pytest.fail(f"Empty state rendering failed: {e}")

    def test_chat_processing_state(self):
        """Test chat component in processing state."""
        try:
            with patch.object(ChatState, 'chat_history', []):
                with patch.object(ChatState, 'current_message', ""):
                    with patch.object(ChatState, 'processing', True):
                        chat = Chat()
                        assert chat is not None
                        print("✓ Processing state works")
        except Exception as e:
            pytest.fail(f"Processing state failed: {e}")

    def test_chat_with_mock_handlers(self):
        """Test chat component with mock event handlers."""
        try:
            mock_set_message = Mock()
            mock_handle_keyup = Mock()
            
            with patch.object(ChatState, 'set_current_message', mock_set_message):
                with patch.object(ChatState, 'handle_keyup', mock_handle_keyup):
                    with patch.object(ChatState, 'chat_history', []):
                        with patch.object(ChatState, 'current_message', ""):
                            with patch.object(ChatState, 'processing', False):
                                chat = Chat()
                                assert chat is not None
                                print("✓ Event handlers integration works")
        except Exception as e:
            pytest.fail(f"Event handlers integration failed: {e}")

    def test_chat_message_content_types(self):
        """Test chat message rendering with different content types."""
        try:
            # Test with simple text
            text_message = Mock(spec=ChatMessage)
            text_message.role = "user"
            text_message.content = "Simple text message"
            text_component = get_chat_message(text_message)
            assert text_component is not None

            # Test with markdown content
            markdown_message = Mock(spec=ChatMessage)
            markdown_message.role = "assistant"
            markdown_message.content = "**Bold text** and *italic text*"
            markdown_component = get_chat_message(markdown_message)
            assert markdown_component is not None

            # Test with empty content
            empty_message = Mock(spec=ChatMessage)
            empty_message.role = "user"
            empty_message.content = ""
            empty_component = get_chat_message(empty_message)
            assert empty_component is not None

            print("✓ Different content types work")
        except Exception as e:
            pytest.fail(f"Content types test failed: {e}")

    def test_chat_compilation(self):
        """Test that chat component can be compiled without errors."""
        try:
            # Create a simple app with just the chat
            app = rx.App()
            
            @app.add_page(route="/test")
            def test_page():
                return rx.box(
                    Chat(),
                    Chat(class_name="custom-chat"),
                )
            
            # Try to compile the component
            with AppHarness(app) as harness:
                # If we can create the harness without exceptions, compilation works
                assert harness is not None
                print("✓ Chat compilation successful")
        except Exception as e:
            pytest.fail(f"Chat compilation failed: {e}")


if __name__ == "__main__":
    # Run individual tests for debugging
    test_instance = TestChatComponent()
    
    print("Running Chat component tests...")
    try:
        test_instance.test_chat_creation_basic()
        test_instance.test_chat_with_messages()
        test_instance.test_chat_with_custom_class()
        test_instance.test_get_chat_message_user()
        test_instance.test_get_chat_message_assistant()
        test_instance.test_chat_state_integration()
        test_instance.test_chat_empty_state()
        test_instance.test_chat_processing_state()
        test_instance.test_chat_with_mock_handlers()
        test_instance.test_chat_message_content_types()
        test_instance.test_chat_compilation()
        print("\n✅ All Chat tests passed!")
    except Exception as e:
        print(f"\n❌ Chat test failed: {e}")
        import traceback
        traceback.print_exc() 