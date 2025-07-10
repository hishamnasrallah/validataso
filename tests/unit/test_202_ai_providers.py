import logging
import os
import sys
from pathlib import Path
from unittest.mock import Mock, patch

import pytest

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.state import AppState

logger = logging.getLogger(__name__)


class TestAIProviderSelection:
    """Test AI provider and model selection functionality."""

    @pytest.fixture
    def app_state(self) -> AppState:
        """Create AppState instance for testing."""
        return AppState()

    def test_initial_ai_provider_state(self, app_state: AppState) -> None:
        """Test initial AI provider configuration."""
        assert app_state.current_ai_provider == "ollama"
        assert app_state.current_model == "deepseek-r1:latest"
        assert app_state.model_selector_open == False
        assert app_state.use_own_api_key == False
        assert len(app_state.available_providers) == 4
        assert "ollama" in app_state.available_providers
        assert "openai" in app_state.available_providers
        assert "anthropic" in app_state.available_providers
        assert "custom" in app_state.available_providers
        logger.info("✅ Test 001 passed")

    def test_toggle_model_selector(self, app_state):
        """Test 002: Model selector toggle functionality"""
        # Initially closed
        assert app_state.model_selector_open == False

        # Toggle open
        app_state.toggle_model_selector()
        assert app_state.model_selector_open == True

        # Toggle closed
        app_state.toggle_model_selector()
        assert app_state.model_selector_open == False
        logger.info("✅ Test 002 passed")

    def test_close_model_selector(self, app_state):
        """Test 003: Model selector close functionality"""
        app_state.model_selector_open = True
        app_state.close_model_selector()
        assert app_state.model_selector_open == False
        logger.info("✅ Test 003 passed")

    def test_set_ai_provider_ollama(self, app_state):
        """Test 004: Set AI provider to Ollama"""
        app_state.set_ai_provider("ollama")
        assert app_state.current_ai_provider == "ollama"
        assert app_state.current_model == "deepseek-r1:latest"
        assert app_state.model_selector_open == False
        logger.info("✅ Test 004 passed")

    def test_set_ai_provider_openai(self, app_state):
        """Test 005: Set AI provider to OpenAI"""
        app_state.set_ai_provider("openai")
        assert app_state.current_ai_provider == "openai"
        assert app_state.current_model == "gpt-4o"
        assert app_state.model_selector_open == False
        logger.info("✅ Test 005 passed")

    def test_set_ai_provider_anthropic(self, app_state):
        """Test 006: Set AI provider to Anthropic"""
        app_state.set_ai_provider("anthropic")
        assert app_state.current_ai_provider == "anthropic"
        assert app_state.current_model == "claude-3-5-sonnet-20241022"
        assert app_state.model_selector_open == False
        logger.info("✅ Test 006 passed")

    def test_set_ai_provider_custom(self, app_state):
        """Test 007: Set AI provider to Custom"""
        app_state.custom_models = ["custom-model-1", "custom-model-2"]
        app_state.set_ai_provider("custom")
        assert app_state.current_ai_provider == "custom"
        assert app_state.current_model == "custom-model-1"
        assert app_state.model_selector_open == False
        logger.info("✅ Test 007 passed")

    def test_set_model(self, app_state):
        """Test 008: Set specific model"""
        app_state.set_model("gpt-4o-mini")
        assert app_state.current_model == "gpt-4o-mini"
        assert app_state.model_selector_open == False
        logger.info("✅ Test 008 passed")

    def test_get_available_models_ollama(self, app_state):
        """Test 009: Get available models for Ollama"""
        app_state.current_ai_provider = "ollama"
        models = app_state.get_available_models()
        expected_models = [
            "deepseek-r1:latest",
            "llama3.2:latest",
            "qwen2.5:latest",
            "codellama:latest",
        ]
        assert models == expected_models
        logger.info("✅ Test 009 passed")

    def test_get_available_models_openai(self, app_state):
        """Test 010: Get available models for OpenAI"""
        app_state.current_ai_provider = "openai"
        models = app_state.get_available_models()
        expected_models = ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo", "o1-preview", "o1-mini"]
        assert models == expected_models
        logger.info("✅ Test 010 passed")

    def test_get_available_models_anthropic(self, app_state):
        """Test 011: Get available models for Anthropic"""
        app_state.current_ai_provider = "anthropic"
        models = app_state.get_available_models()
        expected_models = [
            "claude-3-5-sonnet-20241022",
            "claude-3-5-haiku-20241022",
            "claude-3-opus-20240229",
        ]
        assert models == expected_models
        logger.info("✅ Test 011 passed")

    def test_get_available_models_custom(self, app_state):
        """Test 012: Get available models for Custom"""
        app_state.current_ai_provider = "custom"
        app_state.custom_models = ["model-1", "model-2", "model-3"]
        models = app_state.get_available_models()
        assert models == ["model-1", "model-2", "model-3"]
        logger.info("✅ Test 012 passed")


class TestAPIKeyManagement:
    """Test API key management functionality"""

    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()

    def test_set_openai_api_key(self, app_state):
        """Test 013: Set OpenAI API key"""
        test_key = "sk-test123456789"
        app_state.set_openai_api_key(test_key)
        assert app_state.openai_api_key == test_key
        assert app_state.use_own_api_key == True
        logger.info("✅ Test 013 passed")

    def test_set_openai_api_key_empty(self, app_state):
        """Test 014: Set empty OpenAI API key"""
        app_state.set_openai_api_key("")
        assert app_state.openai_api_key == ""
        # use_own_api_key should not be set to True for empty key
        logger.info("✅ Test 014 passed")

    def test_set_anthropic_api_key(self, app_state):
        """Test 015: Set Anthropic API key"""
        test_key = "sk-ant-test123456789"
        app_state.set_anthropic_api_key(test_key)
        assert app_state.anthropic_api_key == test_key
        assert app_state.use_own_api_key == True
        logger.info("✅ Test 015 passed")

    def test_set_custom_api_endpoint(self, app_state):
        """Test 016: Set custom API endpoint"""
        test_endpoint = "https://api.example.com/v1"
        app_state.set_custom_api_endpoint(test_endpoint)
        assert app_state.custom_api_endpoint == test_endpoint
        logger.info("✅ Test 016 passed")

    def test_set_custom_api_key(self, app_state):
        """Test 017: Set custom API key"""
        test_key = "custom-key-123"
        app_state.set_custom_api_key(test_key)
        assert app_state.custom_api_key == test_key
        assert app_state.use_own_api_key == True
        logger.info("✅ Test 017 passed")

    def test_toggle_use_own_api_key(self, app_state):
        """Test 018: Toggle use own API key"""
        # Initially False
        assert app_state.use_own_api_key == False

        # Toggle to True
        app_state.toggle_use_own_api_key()
        assert app_state.use_own_api_key == True

        # Toggle back to False
        app_state.toggle_use_own_api_key()
        assert app_state.use_own_api_key == False
        logger.info("✅ Test 018 passed")

    def test_add_custom_model(self, app_state):
        """Test 019: Add custom model"""
        app_state.add_custom_model("custom-model-1")
        assert "custom-model-1" in app_state.custom_models

        app_state.add_custom_model("custom-model-2")
        assert "custom-model-2" in app_state.custom_models
        assert len(app_state.custom_models) == 2
        logger.info("✅ Test 019 passed")

    def test_add_custom_model_duplicate(self, app_state):
        """Test 020: Add duplicate custom model"""
        app_state.add_custom_model("duplicate-model")
        app_state.add_custom_model("duplicate-model")
        # Should only appear once
        assert app_state.custom_models.count("duplicate-model") == 1
        logger.info("✅ Test 020 passed")

    def test_add_custom_model_empty(self, app_state):
        """Test 021: Add empty custom model"""
        initial_count = len(app_state.custom_models)
        app_state.add_custom_model("")
        app_state.add_custom_model("   ")
        # Should not add empty models
        assert len(app_state.custom_models) == initial_count
        logger.info("✅ Test 021 passed")


class TestDisplayNames:
    """Test display name functionality"""

    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()

    def test_get_provider_display_name(self, app_state):
        """Test 022: Get provider display names"""
        assert app_state.get_provider_display_name("ollama") == "Ollama (Local)"
        assert app_state.get_provider_display_name("openai") == "OpenAI"
        assert app_state.get_provider_display_name("anthropic") == "Anthropic"
        assert app_state.get_provider_display_name("custom") == "Custom API"
        assert app_state.get_provider_display_name("unknown") == "Unknown"
        logger.info("✅ Test 022 passed")

    def test_get_model_display_name_gpt(self, app_state):
        """Test 023: Get GPT model display names"""
        assert app_state.get_model_display_name("gpt-4o") == "GPT-4o"
        assert app_state.get_model_display_name("gpt-4o-mini") == "GPT-4o Mini"
        assert app_state.get_model_display_name("gpt-3.5-turbo") == "GPT-3.5 Turbo"
        logger.info("✅ Test 023 passed")

    def test_get_model_display_name_o1(self, app_state):
        """Test 024: Get O1 model display names"""
        assert app_state.get_model_display_name("o1-preview") == "O1 Preview"
        assert app_state.get_model_display_name("o1-mini") == "O1 Mini"
        logger.info("✅ Test 024 passed")

    def test_get_model_display_name_claude(self, app_state):
        """Test 025: Get Claude model display names"""
        assert app_state.get_model_display_name("claude-3-5-sonnet-20241022") == "Claude 3.5 Sonnet"
        assert app_state.get_model_display_name("claude-3-5-haiku-20241022") == "Claude 3.5 Haiku"
        assert app_state.get_model_display_name("claude-3-opus-20240229") == "Claude 3 Opus"
        logger.info("✅ Test 025 passed")

    def test_get_model_display_name_ollama(self, app_state):
        """Test 026: Get Ollama model display names"""
        assert app_state.get_model_display_name("deepseek-r1:latest") == "DeepSeek R1"
        assert app_state.get_model_display_name("llama3.2:latest") == "Llama 32"
        assert app_state.get_model_display_name("qwen2.5:latest") == "Qwen 25"
        logger.info("✅ Test 026 passed")

    def test_get_model_display_name_unknown(self, app_state):
        """Test 027: Get unknown model display name"""
        assert app_state.get_model_display_name("unknown-model:v1") == "Unknown-Model"
        assert app_state.get_model_display_name("custom-model") == "Custom-Model"
        logger.info("✅ Test 027 passed")


class TestAIServiceIntegration:
    """Test AI service calling functionality"""

    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()

    @patch("Validata_app.state.AppState._call_ollama")
    def test_call_ai_service_ollama(self, mock_call_ollama, app_state):
        """Test 028: Call AI service with Ollama provider"""
        mock_call_ollama.return_value = "Ollama response"
        app_state.current_ai_provider = "ollama"

        result = app_state.call_ai_service("Test message")

        assert result == "Ollama response"
        mock_call_ollama.assert_called_once_with("Test message")
        logger.info("✅ Test 028 passed")

    @patch("Validata_app.state.AppState._call_openai")
    def test_call_ai_service_openai(self, mock_call_openai, app_state):
        """Test 029: Call AI service with OpenAI provider"""
        mock_call_openai.return_value = "OpenAI response"
        app_state.current_ai_provider = "openai"

        result = app_state.call_ai_service("Test message")

        assert result == "OpenAI response"
        mock_call_openai.assert_called_once_with("Test message")
        logger.info("✅ Test 029 passed")

    @patch("Validata_app.state.AppState._call_anthropic")
    def test_call_ai_service_anthropic(self, mock_call_anthropic, app_state):
        """Test 030: Call AI service with Anthropic provider"""
        mock_call_anthropic.return_value = "Anthropic response"
        app_state.current_ai_provider = "anthropic"

        result = app_state.call_ai_service("Test message")

        assert result == "Anthropic response"
        mock_call_anthropic.assert_called_once_with("Test message")
        logger.info("✅ Test 030 passed")

    @patch("Validata_app.state.AppState._call_custom_api")
    def test_call_ai_service_custom(self, mock_call_custom, app_state):
        """Test 031: Call AI service with Custom provider"""
        mock_call_custom.return_value = "Custom API response"
        app_state.current_ai_provider = "custom"

        result = app_state.call_ai_service("Test message")

        assert result == "Custom API response"
        mock_call_custom.assert_called_once_with("Test message")
        logger.info("✅ Test 031 passed")

    def test_call_ai_service_unknown_provider(self, app_state):
        """Test 032: Call AI service with unknown provider"""
        app_state.current_ai_provider = "unknown"

        with pytest.raises(Exception) as exc_info:
            app_state.call_ai_service("Test message")

        assert "Unknown AI provider: unknown" in str(exc_info.value)
        logger.info("✅ Test 032 passed")

    @patch("Validata_app.api.chat.call_ollama_directly")
    def test_call_ollama_with_current_model(self, mock_ollama_direct, app_state):
        """Test 033: Call Ollama with current model"""
        mock_ollama_direct.return_value = "Ollama direct response"
        # Use the default current model
        expected_model = app_state.current_model  # Should be "deepseek-r1:latest"

        result = app_state._call_ollama("Test message")

        assert result == "Ollama direct response"
        mock_ollama_direct.assert_called_once_with("Test message", expected_model)
        logger.info("✅ Test 033 passed")

    @patch("openai.OpenAI")
    def test_call_openai_with_api_key(self, mock_openai_class, app_state):
        """Test 034: Call OpenAI with API key"""
        # Mock the OpenAI client and streaming response
        mock_client = Mock()
        mock_openai_class.return_value = mock_client

        # Create mock streaming chunks
        chunk1 = Mock()
        chunk1.choices = [Mock()]
        chunk1.choices[0].delta.content = "OpenAI "
        
        chunk2 = Mock()
        chunk2.choices = [Mock()]
        chunk2.choices[0].delta.content = "test "
        
        chunk3 = Mock()
        chunk3.choices = [Mock()]
        chunk3.choices[0].delta.content = "response"
        
        chunk4 = Mock()
        chunk4.choices = [Mock()]
        chunk4.choices[0].delta.content = None  # End marker
        
        # Mock the streaming response
        mock_streaming_response = [chunk1, chunk2, chunk3, chunk4]
        mock_client.chat.completions.create.return_value = iter(mock_streaming_response)

        app_state.use_own_api_key = True
        app_state.openai_api_key = "sk-test123"
        app_state.current_model = "gpt-4o"

        result = app_state._call_openai("Test message")

        assert result == "OpenAI test response"
        mock_openai_class.assert_called_once_with(api_key="sk-test123")
        logger.info("✅ Test 034 passed")

    def test_call_openai_no_api_key(self, app_state):
        """Test 035: Call OpenAI without API key"""
        app_state.use_own_api_key = False
        app_state.openai_api_key = ""

        with pytest.raises(Exception) as exc_info:
            app_state._call_openai("Test message")

        assert "OpenAI API key not configured" in str(exc_info.value)
        logger.info("✅ Test 035 passed")


class TestAIServiceErrorHandling:
    """Test AI service error handling"""

    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()

    @patch("Validata_app.state.AppState._call_ollama")
    def test_call_ai_service_with_error(self, mock_call_ollama, app_state):
        """Test 036: AI service call with error"""
        mock_call_ollama.side_effect = Exception("Connection failed")
        app_state.current_ai_provider = "ollama"

        with pytest.raises(Exception) as exc_info:
            app_state.call_ai_service("Test message")

        assert "Connection failed" in str(exc_info.value)
        logger.info("✅ Test 036 passed")

    @patch("requests.post")
    def test_call_anthropic_api_error(self, mock_post, app_state):
        """Test 037: Anthropic API error handling"""
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = Exception("HTTP 401 Unauthorized")
        mock_post.return_value = mock_response

        app_state.use_own_api_key = True
        app_state.anthropic_api_key = "sk-ant-test"
        app_state.current_model = "claude-3-5-sonnet-20241022"

        with pytest.raises(Exception):
            app_state._call_anthropic("Test message")

        logger.info("✅ Test 037 passed")

    def test_call_anthropic_no_api_key(self, app_state):
        """Test 038: Call Anthropic without API key"""
        app_state.use_own_api_key = False
        app_state.anthropic_api_key = ""

        with pytest.raises(Exception) as exc_info:
            app_state._call_anthropic("Test message")

        assert "Anthropic API key not configured" in str(exc_info.value)
        logger.info("✅ Test 038 passed")

    def test_call_custom_api_no_endpoint(self, app_state):
        """Test 039: Call custom API without endpoint"""
        app_state.custom_api_endpoint = ""

        # Mock the testing environment check to bypass the test mode
        with patch.dict(os.environ, {"TESTING": "false"}):
            with patch("sys.modules", {}):  # Remove pytest from modules
                with pytest.raises(Exception) as exc_info:
                    app_state._call_custom_api("Test message")

        assert "Custom API endpoint not configured" in str(exc_info.value)
        logger.info("✅ Test 039 passed")

    @patch("requests.post")
    def test_call_custom_api_with_auth(self, mock_post, app_state: AppState):
        """Test 040: Call custom API with authentication"""
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {
            "response": "Custom API response"  # The actual implementation expects "response" key
        }
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        app_state.custom_api_endpoint = "https://api.example.com/v1"
        app_state.custom_api_key = "custom-key-123"
        app_state.current_model = "custom-model"

        # Mock the testing environment check to bypass the test mode
        with patch.dict(os.environ, {"TESTING": "false"}):
            with patch("sys.modules", {}):  # Remove pytest from modules
                result = app_state._call_custom_api("Test message")

        assert result == "Custom API response"

        # Verify the request was made with proper headers
        call_args = mock_post.call_args
        headers = call_args[1]["headers"]
        assert headers["Authorization"] == "Bearer custom-key-123"
        assert headers["Content-Type"] == "application/json"

        logger.info("✅ Test 040 passed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"])
