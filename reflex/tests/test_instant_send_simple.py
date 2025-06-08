import pytest
import time
from unittest.mock import patch
from surveychat_app.state import AppState, ChatMessage
import logging

logger = logging.getLogger(__name__)

class TestInstantSendBasics:
    """Test basic instant send functionality without complex mocking"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_instant_input_clearing(self, mock_async, app_state):
        """Test: Input clears instantly on send"""
        test_message = "Hello, this should clear instantly"
        app_state.current_message = test_message
        
        # Mock async processing to do nothing
        mock_async.return_value = None
        
        # Submit the message
        app_state.handle_chat_submit()
        
        # Input should be cleared immediately
        assert app_state.current_message == ""
        logger.info("✅ Instant input clearing test passed")
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_instant_user_message_addition(self, mock_async, app_state):
        """Test: User message appears instantly in chat"""
        test_message = "This should appear immediately"
        app_state.current_message = test_message
        
        # Mock the async processing to avoid AI calls
        mock_async.return_value = None
        
        # Submit the message
        app_state.handle_chat_submit()
        
        # User message should be in chat history immediately
        assert len(app_state.chat_history) >= 1
        assert app_state.chat_history[0].role == "user"
        assert app_state.chat_history[0].content == test_message
        logger.info("✅ Instant user message addition test passed")
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_debounce_functionality(self, mock_async, app_state):
        """Test: Rapid submissions are debounced"""
        # Mock the async processing
        mock_async.return_value = None
        
        # Set up debounce time to current time
        current_time = time.time()
        app_state.send_debounce_time = current_time
        
        # Try to submit immediately (should be debounced)
        app_state.current_message = "Should be debounced"
        app_state.handle_chat_submit()
        
        # Should not have processed due to debounce
        assert len(app_state.chat_history) == 0
        logger.info("✅ Debounce functionality test passed")
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_typing_indicator_activation(self, mock_async, app_state):
        """Test: Typing indicator activates on send"""
        test_message = "Test typing indicator"
        app_state.current_message = test_message
        
        # Mock async processing
        mock_async.return_value = None
        
        # Submit message
        app_state.handle_chat_submit()
        
        # Typing indicator should be active
        assert app_state.show_typing_indicator == True
        logger.info("✅ Typing indicator activation test passed")
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_quick_send_method(self, mock_async, app_state):
        """Test: Quick send method works"""
        test_message = "Quick send test"
        
        # Mock async processing
        mock_async.return_value = None
        
        # Use quick send
        app_state.quick_send(test_message)
        
        # Message should be sent
        user_messages = [msg for msg in app_state.chat_history if msg.role == "user"]
        assert len(user_messages) >= 1
        assert user_messages[0].content == test_message
        logger.info("✅ Quick send method test passed")
    
    def test_is_ready_to_send(self, app_state):
        """Test: Ready to send status checking"""
        # Empty message - not ready
        app_state.current_message = ""
        assert app_state.is_ready_to_send() == False
        
        # Whitespace only - not ready
        app_state.current_message = "   \n\t   "
        assert app_state.is_ready_to_send() == False
        
        # Processing - not ready
        app_state.current_message = "Test message"
        app_state.processing = True
        assert app_state.is_ready_to_send() == False
        
        # Valid message and not processing - ready
        app_state.current_message = "Valid message"
        app_state.processing = False
        assert app_state.is_ready_to_send() == True
        logger.info("✅ Ready to send status test passed")
    
    def test_typing_status_messages(self, app_state):
        """Test: Typing status messages"""
        # No activity
        assert app_state.get_typing_status() == ""
        
        # Typing indicator active
        app_state.show_typing_indicator = True
        assert "thinking" in app_state.get_typing_status().lower()
        
        # Processing active
        app_state.show_typing_indicator = False
        app_state.processing = True
        assert "processing" in app_state.get_typing_status().lower()
        logger.info("✅ Typing status messages test passed")
    
    def test_cancel_processing(self, app_state):
        """Test: Cancel processing functionality"""
        app_state.processing = True
        app_state.show_typing_indicator = True
        
        # Add some typing messages
        app_state.add_message("assistant", "✨", "typing")
        
        # Cancel processing
        app_state.cancel_processing()
        
        # States should be reset
        assert app_state.processing == False
        assert app_state.show_typing_indicator == False
        
        # Typing messages should be removed
        typing_messages = [msg for msg in app_state.chat_history if msg.message_type == "typing"]
        assert len(typing_messages) == 0
        
        # Cancel message should be added
        cancel_messages = [msg for msg in app_state.chat_history if "cancelled" in msg.content.lower()]
        assert len(cancel_messages) >= 1
        logger.info("✅ Cancel processing test passed")
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_retry_last_message(self, mock_async, app_state):
        """Test: Retry last message functionality"""
        # Add some chat history
        app_state.add_message("user", "First message")
        app_state.add_message("assistant", "First response")
        app_state.add_message("user", "Second message")
        app_state.add_message("assistant", "Error occurred")
        
        # Mock async processing
        mock_async.return_value = None
        
        # Retry last message
        app_state.retry_last_message()
        
        # Should have retried the last user message
        user_messages = [msg for msg in app_state.chat_history if msg.role == "user"]
        assert len(user_messages) >= 3  # Original 2 + retry
        assert user_messages[-1].content == "Second message"
        logger.info("✅ Retry last message test passed")


class TestPerformanceMetrics:
    """Test performance metrics for instant send"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_submit_response_time(self, mock_async, app_state):
        """Test: Submit response time is under threshold"""
        test_message = "Performance test message"
        app_state.current_message = test_message
        
        # Mock async processing to prevent actual AI calls
        mock_async.return_value = None
        
        # Measure submit time
        start_time = time.time()
        app_state.handle_chat_submit()
        submit_time = time.time() - start_time
        
        # Submit should be very fast (under 10ms for instant feel)
        assert submit_time < 0.01
        logger.info(f"✅ Submit response time test passed - Time: {submit_time*1000:.2f}ms")
    
    @patch('surveychat_app.state.AppState._process_ai_response_async')
    def test_large_chat_history_performance(self, mock_async, app_state):
        """Test: Performance with large chat history"""
        # Add many messages to chat history
        for i in range(100):
            app_state.add_message("user", f"Message {i}")
            app_state.add_message("assistant", f"Response {i}")
        
        test_message = "Performance test with large history"
        app_state.current_message = test_message
        
        # Mock async processing
        mock_async.return_value = None
        
        # Submit should still be fast
        start_time = time.time()
        app_state.handle_chat_submit()
        submit_time = time.time() - start_time
        
        assert submit_time < 0.02  # Allow slightly more time for large history
        logger.info(f"✅ Large history performance test passed - Time: {submit_time*1000:.2f}ms")
    
    def test_memory_cleanup(self, app_state):
        """Test: Memory is properly cleaned up"""
        # Test that typing messages don't accumulate
        for i in range(10):
            app_state.add_message("assistant", "✨", "typing")
        
        # Clean up typing messages
        app_state._remove_typing_messages()
        
        # Should have no typing messages
        typing_messages = [msg for msg in app_state.chat_history if msg.message_type == "typing"]
        assert len(typing_messages) == 0
        logger.info("✅ Memory cleanup test passed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"]) 