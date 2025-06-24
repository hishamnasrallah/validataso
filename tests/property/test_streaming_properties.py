import pytest
import time
import threading
from unittest.mock import Mock, patch, MagicMock
from surveychat_app.state import AppState, ChatMessage
import logging
from hypothesis import given, strategies as st, assume, settings, Verbosity
from hypothesis.stateful import RuleBasedStateMachine, rule, initialize, invariant
import string
import json
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class TestStreamingProperties:
    """Property-based tests for streaming chat functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()
    
    @given(st.text(min_size=1, max_size=1000))
    def test_streaming_content_accumulation_property(self, content):
        """Property 400: Streaming content accumulates correctly for any input"""
        app_state = AppState()
        app_state.streaming_active = True
        app_state.stream_message_id = "prop-test"
        app_state.current_stream_content = ""
        app_state.stream_token_count = 0
        
        # Split content into tokens and process
        tokens = list(content)  # Character-by-character streaming
        expected_content = ""
        
        for i, token in enumerate(tokens):
            app_state.process_stream_token(token)
            expected_content += token
            
            # Invariant: content should match expectation
            assert app_state.current_stream_content == expected_content
            assert app_state.stream_token_count == i + 1
        
        logger.info(f"✅ Property 400 passed for content length {len(content)}")
    
    @given(st.lists(st.text(min_size=1, max_size=100), min_size=1, max_size=50))
    def test_streaming_token_order_property(self, tokens):
        """Property 401: Token order is preserved during streaming"""
        app_state = AppState()
        app_state.streaming_active = True
        app_state.stream_message_id = "order-test"
        app_state.current_stream_content = ""
        app_state.stream_buffer = []
        
        for token in tokens:
            app_state.process_stream_token(token)
        
        # Invariant: buffer order matches input order
        assert app_state.stream_buffer == tokens
        
        # Invariant: content is concatenation in order
        expected_content = "".join(tokens)
        assert app_state.current_stream_content == expected_content
        
        logger.info(f"✅ Property 401 passed for {len(tokens)} tokens")
    
    @given(st.integers(min_value=1, max_value=1000))
    def test_streaming_token_count_property(self, num_tokens):
        """Property 402: Token count is always accurate"""
        app_state = AppState()
        app_state.streaming_active = True
        app_state.stream_message_id = "count-test"
        app_state.stream_token_count = 0
        
        for i in range(num_tokens):
            app_state.process_stream_token(f"token{i}")
            
            # Invariant: count matches number of processed tokens
            assert app_state.stream_token_count == i + 1
        
        # Final invariant
        assert app_state.stream_token_count == num_tokens
        
        logger.info(f"✅ Property 402 passed for {num_tokens} tokens")
    
    @given(st.text(min_size=0, max_size=500))
    def test_streaming_state_consistency_property(self, message):
        """Property 403: Streaming state remains consistent"""
        app_state = AppState()
        
        # Start streaming
        if message.strip():  # Only test with non-empty messages
            app_state.start_streaming(message)
            
            # Invariants during streaming
            assert app_state.streaming_active == True
            assert isinstance(app_state.stream_message_id, str)
            assert app_state.stream_message_id != ""
            assert app_state.stream_start_time > 0
            assert app_state.stream_token_count >= 0
            assert app_state.stream_error_count >= 0
            assert isinstance(app_state.current_stream_content, str)
            assert isinstance(app_state.stream_buffer, list)
            
            # Stop streaming
            app_state.stop_streaming()
            
            # Invariants after stopping
            assert app_state.streaming_active == False
            assert app_state.current_stream_content == ""
            assert app_state.stream_buffer == []
            assert app_state.stream_message_id == ""
            assert app_state.stream_token_count == 0
        
        logger.info("✅ Property 403 passed")
