import pytest
import json
from unittest.mock import Mock, patch, MagicMock
from surveychat_app.state import AppState
import logging

logger = logging.getLogger(__name__)

class TestModelProviderConfiguration:
    """Test model provider configuration and switching"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    def test_provider_configurations(self, app_state):
        """Test 142: Provider configuration mappings"""
        # Test Ollama configuration
        app_state.set_ai_provider("ollama")
        models = app_state.get_available_models()
        assert "deepseek-r1:latest" in models
        assert "llama3.2:latest" in models
        
        # Test OpenAI configuration
        app_state.set_ai_provider("openai")
        models = app_state.get_available_models()
        assert "gpt-4o" in models
        assert "gpt-4o-mini" in models
        
        # Test Anthropic configuration
        app_state.set_ai_provider("anthropic")
        models = app_state.get_available_models()
        assert "claude-3-5-sonnet-20241022" in models
        assert "claude-3-5-haiku-20241022" in models
        
        logger.info("✅ Test 142 passed")
    
    def test_model_switching_preserves_provider(self, app_state):
        """Test 143: Model switching preserves provider"""
        app_state.set_ai_provider("openai")
        original_provider = app_state.current_ai_provider
        
        app_state.set_model("gpt-4o-mini")
        
        assert app_state.current_ai_provider == original_provider
        assert app_state.current_model == "gpt-4o-mini"
        logger.info("✅ Test 143 passed")
    
    def test_provider_switching_updates_model(self, app_state):
        """Test 144: Provider switching updates default model"""
        app_state.set_ai_provider("openai")
        assert app_state.current_model == "gpt-4o"
        
        app_state.set_ai_provider("anthropic")
        assert app_state.current_model == "claude-3-5-sonnet-20241022"
        
        app_state.set_ai_provider("ollama")
        assert app_state.current_model == "deepseek-r1:latest"
        logger.info("✅ Test 144 passed")
    
    def test_custom_provider_with_models(self, app_state):
        """Test 145: Custom provider with custom models"""
        custom_models = ["custom-gpt-4", "custom-claude", "local-llama"]
        app_state.custom_models = custom_models
        app_state.set_ai_provider("custom")
        
        assert app_state.current_ai_provider == "custom"
        assert app_state.current_model == "custom-gpt-4"
        assert app_state.get_available_models() == custom_models
        logger.info("✅ Test 145 passed")
    
    def test_custom_provider_empty_models(self, app_state):
        """Test 146: Custom provider with no models"""
        app_state.custom_models = []
        app_state.set_ai_provider("custom")
        
        assert app_state.current_ai_provider == "custom"
        assert app_state.current_model == ""
        assert app_state.get_available_models() == []
        logger.info("✅ Test 146 passed")


class TestOllamaIntegration:
    """Test Ollama API integration"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @patch('surveychat_app.api.chat.call_ollama_directly')
    def test_call_ollama_success(self, mock_ollama_call, app_state):
        """Test 147: Successful Ollama API call"""
        expected_response = "This is a response from Ollama"
        mock_ollama_call.return_value = expected_response
        
        app_state.current_ai_provider = "ollama"
        app_state.current_model = "deepseek-r1:latest"
        
        result = app_state._call_ollama("Test message")
        
        assert result == expected_response
        mock_ollama_call.assert_called_once_with("Test message", "deepseek-r1:latest")
        logger.info("✅ Test 147 passed")
    
    @patch('surveychat_app.api.chat.call_ollama_directly')
    def test_call_ollama_fallback_model(self, mock_ollama_call, app_state):
        """Test 148: Ollama call with fallback model"""
        expected_response = "Response with fallback model"
        mock_ollama_call.return_value = expected_response
        
        app_state.current_ai_provider = "ollama"
        app_state.current_model = ""  # Empty model triggers fallback to settings
        
        with patch('surveychat_app.state.settings') as mock_settings:
            mock_settings.OLLAMA_MODEL = "fallback-model:latest"
            result = app_state._call_ollama("Test message")
        
        assert result == expected_response
        mock_ollama_call.assert_called_once_with("Test message", "fallback-model:latest")
        logger.info("✅ Test 148 passed")
    
    @patch('surveychat_app.api.chat.call_ollama_directly')
    def test_call_ollama_connection_error(self, mock_ollama_call, app_state):
        """Test 149: Ollama connection error"""
        mock_ollama_call.side_effect = Exception("Connection refused")
        
        app_state.current_ai_provider = "ollama"
        app_state.current_model = "deepseek-r1:latest"
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_ollama("Test message")
        
        assert "Connection refused" in str(exc_info.value)
        logger.info("✅ Test 149 passed")
    
    @patch('surveychat_app.api.chat.call_ollama_directly')
    def test_call_ollama_empty_response(self, mock_ollama_call, app_state):
        """Test 150: Ollama empty response"""
        mock_ollama_call.return_value = ""
        
        app_state.current_ai_provider = "ollama"
        app_state.current_model = "deepseek-r1:latest"
        
        result = app_state._call_ollama("Test message")
        assert result == ""
        logger.info("✅ Test 150 passed")


class TestOpenAIIntegration:
    """Test OpenAI API integration"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @patch('openai.OpenAI')
    def test_call_openai_success(self, mock_openai_class, app_state):
        """Test 151: Successful OpenAI API call"""
        # Mock the OpenAI client and response
        mock_client = Mock()
        mock_openai_class.return_value = mock_client
        
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "OpenAI response content"
        mock_client.chat.completions.create.return_value = mock_response
        
        app_state.current_ai_provider = "openai"
        app_state.current_model = "gpt-4o"
        app_state.use_own_api_key = True
        app_state.openai_api_key = "sk-test123"
        
        result = app_state._call_openai("Test message")
        
        assert result == "OpenAI response content"
        mock_openai_class.assert_called_once_with(api_key="sk-test123")
        
        # Verify the API call parameters
        call_args = mock_client.chat.completions.create.call_args[1]
        assert call_args['model'] == "gpt-4o"
        assert len(call_args['messages']) == 2
        assert call_args['messages'][0]['role'] == "system"
        assert call_args['messages'][1]['content'] == "Test message"
        logger.info("✅ Test 151 passed")
    
    def test_call_openai_no_api_key(self, app_state):
        """Test 152: OpenAI call without API key"""
        app_state.current_ai_provider = "openai"
        app_state.use_own_api_key = False
        app_state.openai_api_key = ""
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_openai("Test message")
        
        assert "OpenAI API key not provided" in str(exc_info.value)
        logger.info("✅ Test 152 passed")
    
    @patch('openai.OpenAI')
    def test_call_openai_api_error(self, mock_openai_class, app_state):
        """Test 153: OpenAI API error"""
        mock_client = Mock()
        mock_openai_class.return_value = mock_client
        mock_client.chat.completions.create.side_effect = Exception("API rate limit exceeded")
        
        app_state.current_ai_provider = "openai"
        app_state.use_own_api_key = True
        app_state.openai_api_key = "sk-test123"
        app_state.current_model = "gpt-4o"
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_openai("Test message")
        
        assert "API rate limit exceeded" in str(exc_info.value)
        logger.info("✅ Test 153 passed")
    
    @patch('openai.OpenAI')
    def test_call_openai_invalid_model(self, mock_openai_class, app_state):
        """Test 154: OpenAI call with invalid model"""
        mock_client = Mock()
        mock_openai_class.return_value = mock_client
        mock_client.chat.completions.create.side_effect = Exception("Invalid model specified")
        
        app_state.current_ai_provider = "openai"
        app_state.use_own_api_key = True
        app_state.openai_api_key = "sk-test123"
        app_state.current_model = "invalid-model"
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_openai("Test message")
        
        assert "Invalid model specified" in str(exc_info.value)
        logger.info("✅ Test 154 passed")


class TestAnthropicIntegration:
    """Test Anthropic API integration"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @patch('requests.post')
    def test_call_anthropic_success(self, mock_post, app_state):
        """Test 155: Successful Anthropic API call"""
        # Mock successful response
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {
            "content": [{"text": "Anthropic response content"}]
        }
        mock_post.return_value = mock_response
        
        app_state.current_ai_provider = "anthropic"
        app_state.current_model = "claude-3-5-sonnet-20241022"
        app_state.use_own_api_key = True
        app_state.anthropic_api_key = "sk-ant-test123"
        
        result = app_state._call_anthropic("Test message")
        
        assert result == "Anthropic response content"
        
        # Verify the API call
        call_args = mock_post.call_args
        assert call_args[0][0] == "https://api.anthropic.com/v1/messages"
        headers = call_args[1]['headers']
        assert headers['x-api-key'] == "sk-ant-test123"
        assert headers['anthropic-version'] == "2023-06-01"
        logger.info("✅ Test 155 passed")
    
    def test_call_anthropic_no_api_key(self, app_state):
        """Test 156: Anthropic call without API key"""
        app_state.current_ai_provider = "anthropic"
        app_state.use_own_api_key = False
        app_state.anthropic_api_key = ""
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_anthropic("Test message")
        
        assert "Anthropic API key not provided" in str(exc_info.value)
        logger.info("✅ Test 156 passed")
    
    @patch('requests.post')
    def test_call_anthropic_api_error(self, mock_post, app_state):
        """Test 157: Anthropic API error"""
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = Exception("HTTP 401 Unauthorized")
        mock_post.return_value = mock_response
        
        app_state.current_ai_provider = "anthropic"
        app_state.use_own_api_key = True
        app_state.anthropic_api_key = "sk-ant-invalid"
        app_state.current_model = "claude-3-5-sonnet-20241022"
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_anthropic("Test message")
        
        assert "HTTP 401 Unauthorized" in str(exc_info.value)
        logger.info("✅ Test 157 passed")
    
    @patch('requests.post')
    def test_call_anthropic_malformed_response(self, mock_post, app_state):
        """Test 158: Anthropic malformed response"""
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {"error": "Invalid request format"}
        mock_post.return_value = mock_response
        
        app_state.current_ai_provider = "anthropic"
        app_state.use_own_api_key = True
        app_state.anthropic_api_key = "sk-ant-test123"
        app_state.current_model = "claude-3-5-sonnet-20241022"
        
        result = app_state._call_anthropic("Test message")
        
        assert result == "No response generated"
        logger.info("✅ Test 158 passed")


class TestCustomAPIIntegration:
    """Test Custom API integration"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    @patch('sys.modules')
    @patch('os.getenv')
    @patch('requests.post')
    def test_call_custom_api_success(self, mock_post, mock_getenv, mock_sys_modules, app_state):
        """Test 159: Successful Custom API call"""
        # Mock environment to not be in test mode
        mock_getenv.return_value = "false"
        # Mock sys.modules to not contain pytest
        mock_sys_modules.__contains__ = lambda self, x: x != 'pytest'
        
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {
            "response": "Custom API response"
        }
        mock_post.return_value = mock_response
        
        app_state.current_ai_provider = "custom"
        app_state.custom_api_endpoint = "https://api.example.com/v1"
        app_state.custom_api_key = "custom-key-123"
        app_state.current_model = "custom-model"
        
        result = app_state._call_custom_api("Test message")
        
        assert result == "Custom API response"
        
        # Verify the API call
        call_args = mock_post.call_args
        assert call_args[0][0] == "https://api.example.com/v1"
        headers = call_args[1]['headers']
        assert headers['Authorization'] == "Bearer custom-key-123"
        logger.info("✅ Test 159 passed")
    
    @patch('sys.modules')
    @patch('os.getenv')
    def test_call_custom_api_no_endpoint(self, mock_getenv, mock_sys_modules, app_state):
        """Test 160: Custom API call without endpoint"""
        # Mock environment to not be in test mode
        mock_getenv.return_value = "false"
        # Mock sys.modules to not contain pytest
        mock_sys_modules.__contains__ = lambda self, x: x != 'pytest'
        
        app_state.current_ai_provider = "custom"
        app_state.custom_api_endpoint = ""
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_custom_api("Test message")
        
        assert "Custom API endpoint not configured" in str(exc_info.value)
        logger.info("✅ Test 160 passed")
    
    @patch('sys.modules')
    @patch('os.getenv')
    @patch('requests.post')
    def test_call_custom_api_no_auth(self, mock_post, mock_getenv, mock_sys_modules, app_state):
        """Test 161: Custom API call without authentication"""
        # Mock environment to not be in test mode
        mock_getenv.return_value = "false"
        # Mock sys.modules to not contain pytest
        mock_sys_modules.__contains__ = lambda self, x: x != 'pytest'
        
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {
            "response": "Response without auth"
        }
        mock_post.return_value = mock_response
        
        app_state.current_ai_provider = "custom"
        app_state.custom_api_endpoint = "https://api.example.com/v1"
        app_state.custom_api_key = ""  # No API key
        app_state.current_model = "custom-model"
        
        result = app_state._call_custom_api("Test message")
        
        assert result == "Response without auth"
        
        # Verify no Authorization header was sent
        call_args = mock_post.call_args
        headers = call_args[1]['headers']
        assert 'Authorization' not in headers
        logger.info("✅ Test 161 passed")
    
    @patch('sys.modules')
    @patch('os.getenv')
    @patch('requests.post')
    def test_call_custom_api_connection_error(self, mock_post, mock_getenv, mock_sys_modules, app_state):
        """Test 162: Custom API connection error"""
        # Mock environment to not be in test mode
        mock_getenv.return_value = "false"
        # Mock sys.modules to not contain pytest
        mock_sys_modules.__contains__ = lambda self, x: x != 'pytest'
        
        mock_post.side_effect = Exception("Connection timeout")
        
        app_state.current_ai_provider = "custom"
        app_state.custom_api_endpoint = "https://api.example.com/v1"
        app_state.current_model = "custom-model"
        
        with pytest.raises(Exception) as exc_info:
            app_state._call_custom_api("Test message")
        
        assert "Connection timeout" in str(exc_info.value)
        logger.info("✅ Test 162 passed")


class TestAIServiceRouting:
    """Test AI service routing and error handling"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    def test_call_ai_service_unknown_provider(self, app_state):
        """Test 163: AI service call with unknown provider"""
        app_state.current_ai_provider = "unknown-provider"
        
        with pytest.raises(Exception) as exc_info:
            app_state.call_ai_service("Test message")
        
        assert "Unknown AI provider: unknown-provider" in str(exc_info.value)
        logger.info("✅ Test 163 passed")
    
    @patch('surveychat_app.state.AppState._call_ollama')
    @patch('surveychat_app.state.AppState._call_openai')
    @patch('surveychat_app.state.AppState._call_anthropic')
    @patch('surveychat_app.state.AppState._call_custom_api')
    def test_call_ai_service_routing(self, mock_custom, mock_anthropic, mock_openai, mock_ollama, app_state):
        """Test 164: AI service routing to correct provider"""
        mock_ollama.return_value = "Ollama response"
        mock_openai.return_value = "OpenAI response"
        mock_anthropic.return_value = "Anthropic response"
        mock_custom.return_value = "Custom response"
        
        test_message = "Test routing message"
        
        # Test Ollama routing
        app_state.current_ai_provider = "ollama"
        result = app_state.call_ai_service(test_message)
        assert result == "Ollama response"
        mock_ollama.assert_called_with(test_message)
        
        # Test OpenAI routing
        app_state.current_ai_provider = "openai"
        result = app_state.call_ai_service(test_message)
        assert result == "OpenAI response"
        mock_openai.assert_called_with(test_message)
        
        # Test Anthropic routing
        app_state.current_ai_provider = "anthropic"
        result = app_state.call_ai_service(test_message)
        assert result == "Anthropic response"
        mock_anthropic.assert_called_with(test_message)
        
        # Test Custom routing
        app_state.current_ai_provider = "custom"
        result = app_state.call_ai_service(test_message)
        assert result == "Custom response"
        mock_custom.assert_called_with(test_message)
        
        logger.info("✅ Test 164 passed")
    
    @patch('surveychat_app.state.AppState._call_ollama')
    def test_call_ai_service_provider_error_propagation(self, mock_ollama, app_state):
        """Test 165: Error propagation from provider methods"""
        mock_ollama.side_effect = Exception("Ollama is not running")
        
        app_state.current_ai_provider = "ollama"
        
        with pytest.raises(Exception) as exc_info:
            app_state.call_ai_service("Test message")
        
        assert "Ollama is not running" in str(exc_info.value)
        logger.info("✅ Test 165 passed")


class TestModelValidation:
    """Test model validation and safety checks"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()
    
    def test_validate_message_length(self, app_state):
        """Test 166: Message length validation"""
        # Test normal message
        normal_message = "This is a normal length message"
        try:
            app_state.call_ai_service(normal_message)
        except Exception as e:
            # Should fail for provider reasons, not message length
            assert "message too long" not in str(e).lower()
        
        # Test very long message
        long_message = "x" * 100000  # 100k characters
        with patch('surveychat_app.state.AppState._call_ollama') as mock_call:
            mock_call.return_value = "Response"
            app_state.current_ai_provider = "ollama"
            
            # Should still work - we don't enforce length limits
            result = app_state.call_ai_service(long_message)
            assert result == "Response"
        
        logger.info("✅ Test 166 passed")
    
    def test_validate_message_content(self, app_state):
        """Test 167: Message content validation"""
        # Test empty message
        with patch('surveychat_app.state.AppState._call_ollama') as mock_call:
            mock_call.return_value = "Response to empty"
            app_state.current_ai_provider = "ollama"
            
            result = app_state.call_ai_service("")
            assert result == "Response to empty"
        
        # Test special characters
        special_message = "Test with special chars: !@#$%^&*()[]{}|;:'\",.<>?/~`"
        with patch('surveychat_app.state.AppState._call_ollama') as mock_call:
            mock_call.return_value = "Response to special"
            app_state.current_ai_provider = "ollama"
            
            result = app_state.call_ai_service(special_message)
            assert result == "Response to special"
        
        logger.info("✅ Test 167 passed")
    
    def test_provider_model_compatibility(self, app_state):
        """Test 168: Provider and model compatibility"""
        # OpenAI models should only work with OpenAI provider
        app_state.set_ai_provider("openai")
        openai_models = app_state.get_available_models()
        assert all("gpt" in model.lower() or "o1" in model.lower() for model in openai_models)
        
        # Anthropic models should only work with Anthropic provider
        app_state.set_ai_provider("anthropic")
        anthropic_models = app_state.get_available_models()
        assert all("claude" in model.lower() for model in anthropic_models)
        
        # Ollama models should only work with Ollama provider
        app_state.set_ai_provider("ollama")
        ollama_models = app_state.get_available_models()
        assert all(":" in model for model in ollama_models)  # Ollama models have tags
        
        logger.info("✅ Test 168 passed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"]) 