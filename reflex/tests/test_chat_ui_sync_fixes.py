import pytest
import time
import threading
from unittest.mock import Mock, patch, MagicMock
from surveychat_app.state import AppState, Question, ChatMessage
import logging

logger = logging.getLogger(__name__)

class TestChatUIRefreshFixes:
    """Test fixes for chat UI refresh and synchronization issues"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_model_selector_triggers_ui_refresh(self, app_state):
        """Test 001: Model selector toggle triggers UI state refresh"""
        # Simulate background state change
        app_state.add_message("assistant", "Hidden message until refresh")
        app_state.processing = False
        
        # Store state before refresh trigger
        message_before = app_state.chat_history[-1].content
        processing_before = app_state.processing
        
        # User clicks model selector (this triggers UI refresh)
        initial_selector_state = app_state.model_selector_open
        app_state.toggle_model_selector()
        app_state.toggle_model_selector()  # Toggle back
        
        # After UI interaction, state should be visible
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].content == message_before
        assert app_state.processing == processing_before
        assert app_state.model_selector_open == initial_selector_state
        
        logger.info("✅ Test 001 passed - Model selector refresh trigger works")
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_chat_response_shows_after_ui_interaction(self, mock_ai, app_state):
        """Test 002: Chat response appears after UI interaction"""
        test_message = "make a survey about pie"
        mock_ai.return_value = "I'll help you create a pie survey"
        
        app_state.current_message = test_message
        app_state.handle_chat_submit()
        
        # Wait for background processing
        time.sleep(0.3)
        
        # Messages might not be visible until UI interaction
        # Simulate user clicking something to refresh UI
        app_state.toggle_model_selector()
        app_state.toggle_model_selector()
        
        # Now messages should be visible
        user_messages = [msg for msg in app_state.chat_history if msg.role == "user"]
        assistant_messages = [msg for msg in app_state.chat_history if msg.role == "assistant"]
        
        assert len(user_messages) >= 1
        assert user_messages[0].content == test_message
        assert len(assistant_messages) >= 1
        assert app_state.processing == False
        
        logger.info("✅ Test 002 passed - Chat response visible after UI interaction")
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_survey_questions_appear_after_refresh(self, mock_ai, app_state):
        """Test 003: Survey questions appear after UI refresh trigger"""
        survey_prompt = "create survey about customer satisfaction"
        mock_ai.return_value = "Creating customer satisfaction survey"
        
        app_state.current_message = survey_prompt
        initial_question_count = len(app_state.survey_questions)
        
        app_state.handle_chat_submit()
        time.sleep(0.4)  # Wait for survey generation
        
        # Trigger UI refresh
        app_state.set_ai_provider("anthropic")
        app_state.set_ai_provider("ollama")  # Back to original
        
        # Survey should now be visible
        assert app_state.current_survey.topic == "customer satisfaction"
        assert len(app_state.survey_questions) > initial_question_count
        
        # Question messages should be in chat
        question_messages = [msg for msg in app_state.chat_history if msg.message_type == "question"]
        assert len(question_messages) > 0
        
        logger.info("✅ Test 003 passed - Survey questions visible after refresh")
    
    def test_navigation_triggers_state_sync(self, app_state):
        """Test 004: Navigation triggers state synchronization"""
        # Add background state changes
        app_state.add_message("user", "Navigation sync test")
        app_state.current_survey.title = "Background Survey"
        app_state.processing = False
        
        initial_page = app_state.current_page
        
        # Navigate away and back (triggers refresh)
        app_state.navigate_to("responses")
        app_state.navigate_to(initial_page)
        
        # State should be synchronized
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].content == "Navigation sync test"
        assert app_state.current_survey.title == "Background Survey"
        assert app_state.processing == False
        
        logger.info("✅ Test 004 passed - Navigation triggers sync")
    
    def test_view_mode_change_syncs_state(self, app_state):
        """Test 005: View mode change synchronizes state"""
        # Background state updates
        app_state.add_message("assistant", "View mode sync test")
        app_state.survey_questions = [Question(question_text="Sync test question")]
        
        initial_view = app_state.current_view_mode
        
        # Change view mode (triggers refresh)
        app_state.set_view_mode("responses")
        app_state.set_view_mode(initial_view)
        
        # State should be synchronized
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].content == "View mode sync test"
        assert len(app_state.survey_questions) == 1
        assert app_state.survey_questions[0].question_text == "Sync test question"
        
        logger.info("✅ Test 005 passed - View mode change syncs state")
    
    def test_provider_change_triggers_refresh(self, app_state):
        """Test 006: AI provider change triggers UI refresh"""
        # Background updates
        app_state.add_message("user", "Provider change test")
        app_state.current_survey.topic = "Provider Test Topic"
        
        initial_provider = app_state.current_ai_provider
        
        # Change provider (triggers refresh)
        app_state.set_ai_provider("openai")
        app_state.set_ai_provider(initial_provider)
        
        # State should be visible
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].content == "Provider change test"
        assert app_state.current_survey.topic == "Provider Test Topic"
        assert app_state.current_ai_provider == initial_provider
        
        logger.info("✅ Test 006 passed - Provider change triggers refresh")
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_concurrent_processing_and_ui_sync(self, mock_ai, app_state):
        """Test 007: Concurrent processing with UI sync triggers"""
        messages = ["Message 1", "Message 2", "Message 3"]
        mock_ai.side_effect = lambda msg: f"Response to {msg}"
        
        # Send multiple messages rapidly
        for i, msg in enumerate(messages):
            app_state.current_message = msg
            app_state.handle_chat_submit()
            time.sleep(0.1)
            
            # Trigger UI refresh every other message
            if i % 2 == 0:
                app_state.toggle_model_selector()
                app_state.toggle_model_selector()
        
        # Wait for all processing
        time.sleep(0.6)
        
        # Final UI refresh
        app_state.set_view_mode("builder")
        
        # All messages should be visible
        user_messages = [msg for msg in app_state.chat_history if msg.role == "user"]
        assistant_messages = [msg for msg in app_state.chat_history if msg.role == "assistant" and msg.message_type == "text"]
        
        assert len(user_messages) >= 3
        assert len(assistant_messages) >= 3
        
        logger.info("✅ Test 007 passed - Concurrent processing with UI sync")
    
    def test_error_handling_with_ui_refresh(self, app_state):
        """Test 008: Error handling maintains UI synchronization"""
        @patch('surveychat_app.state.AppState.call_ai_service')
        def run_error_test(mock_ai):
            mock_ai.side_effect = Exception("Simulated AI error")
            
            app_state.current_message = "Error handling test"
            app_state.handle_chat_submit()
            
            time.sleep(0.2)  # Wait for error handling
            
            # Trigger UI refresh
            app_state.toggle_model_selector()
            app_state.toggle_model_selector()
            
            # Error state should be synchronized
            assert app_state.processing == False
            assert app_state.show_typing_indicator == False
            
            error_messages = [
                msg for msg in app_state.chat_history 
                if msg.role == "assistant" and "error" in msg.content.lower()
            ]
            assert len(error_messages) >= 1
        
        run_error_test()
        logger.info("✅ Test 008 passed - Error handling with UI refresh")
    
    def test_typing_indicator_cleanup_after_refresh(self, app_state):
        """Test 009: Typing indicators cleaned up after UI refresh"""
        @patch('surveychat_app.state.AppState.call_ai_service')
        def run_typing_test(mock_ai):
            mock_ai.return_value = "Response after typing cleanup"
            
            app_state.current_message = "Typing cleanup test"
            app_state.handle_chat_submit()
            
            time.sleep(0.2)  # Wait for processing
            
            # Trigger UI refresh
            app_state.navigate_to("surveys")
            
            # No typing messages should remain
            typing_messages = [
                msg for msg in app_state.chat_history 
                if msg.message_type in ["typing", "thinking"]
            ]
            assert len(typing_messages) == 0
            
            # Should have clean final messages
            user_messages = [msg for msg in app_state.chat_history if msg.role == "user"]
            assistant_messages = [msg for msg in app_state.chat_history if msg.role == "assistant" and msg.message_type == "text"]
            
            assert len(user_messages) >= 1
            assert len(assistant_messages) >= 1
        
        run_typing_test()
        logger.info("✅ Test 009 passed - Typing indicator cleanup")
    
    def test_question_approval_state_after_refresh(self, app_state):
        """Test 010: Question approval state synchronized after refresh"""
        # Set up questions
        questions = [
            Question(id="q1", question_text="Question 1"),
            Question(id="q2", question_text="Question 2"),
            Question(id="q3", question_text="Question 3")
        ]
        app_state.survey_questions = questions
        
        # Approve/reject questions
        app_state.approve_question("q1")
        app_state.approve_question("q3")
        app_state.reject_question("q2")
        
        # Multiple UI refresh triggers
        app_state.toggle_model_selector()
        app_state.set_view_mode("responses")
        app_state.set_view_mode("builder")
        app_state.navigate_to("settings")
        app_state.navigate_to("surveys")
        
        # Approval state should persist
        assert app_state.get_approval_status("q1") == True
        assert app_state.get_approval_status("q2") == False
        assert app_state.get_approval_status("q3") == True
        
        # Summary should be correct
        summary = app_state.get_approval_summary()
        assert summary["approved"] == 2
        assert summary["rejected"] == 1
        assert summary["pending"] == 0
        
        logger.info("✅ Test 010 passed - Question approval state persists")

class TestUIRefreshPerformance:
    """Test performance aspects of UI refresh mechanisms"""
    
    @pytest.fixture
    def app_state(self):
        return AppState()
    
    def test_refresh_trigger_performance(self, app_state):
        """Test 011: UI refresh triggers perform efficiently"""
        # Add large amount of state
        for i in range(100):
            app_state.add_message("user", f"Performance test message {i}")
        
        # Time multiple refresh triggers
        start_time = time.time()
        
        for _ in range(10):
            app_state.toggle_model_selector()
            app_state.toggle_model_selector()
        
        refresh_time = time.time() - start_time
        
        # Should complete quickly even with large state
        assert refresh_time < 1.0  # Less than 1 second for 10 refresh cycles
        assert len(app_state.chat_history) == 100
        
        logger.info("✅ Test 011 passed - Refresh triggers perform efficiently")
    
    def test_state_consistency_across_rapid_refreshes(self, app_state):
        """Test 012: State consistency across rapid UI refreshes"""
        # Set up initial state
        app_state.add_message("user", "Consistency test")
        app_state.current_survey.title = "Consistency Survey"
        app_state.current_ai_provider = "anthropic"
        
        # Rapid UI interactions
        for i in range(20):
            app_state.toggle_model_selector()
            app_state.set_view_mode("responses" if i % 2 == 0 else "builder")
            app_state.navigate_to("settings" if i % 3 == 0 else "surveys")
        
        # State should remain consistent
        assert len(app_state.chat_history) == 1
        assert app_state.chat_history[0].content == "Consistency test"
        assert app_state.current_survey.title == "Consistency Survey"
        assert app_state.current_ai_provider == "anthropic"
        
        logger.info("✅ Test 012 passed - State consistent across rapid refreshes")
    
    @patch('surveychat_app.state.AppState.call_ai_service')
    def test_memory_efficiency_with_refreshes(self, mock_ai, app_state):
        """Test 013: Memory efficiency with frequent UI refreshes"""
        import sys
        
        mock_ai.return_value = "Memory test response"
        
        initial_memory = sys.getsizeof(app_state.chat_history)
        
        # Add messages with frequent refreshes
        for i in range(50):
            app_state.current_message = f"Memory test {i}"
            app_state.handle_chat_submit()
            
            # Refresh every few messages
            if i % 5 == 0:
                app_state.toggle_model_selector()
                app_state.toggle_model_selector()
            
            time.sleep(0.01)  # Small delay
        
        time.sleep(0.5)  # Wait for all processing
        
        final_memory = sys.getsizeof(app_state.chat_history)
        
        # Memory should scale reasonably
        assert final_memory > initial_memory
        assert len(app_state.chat_history) >= 50  # At least user messages
        
        # Operations should still be fast
        start_time = time.time()
        app_state.toggle_model_selector()
        operation_time = time.time() - start_time
        assert operation_time < 0.1
        
        logger.info("✅ Test 013 passed - Memory efficient with refreshes")

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"]) 