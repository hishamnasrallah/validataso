import pytest
import logging
import os
from unittest.mock import patch, MagicMock
from surveychat_app.state import AppState
from surveychat_app.core.config import settings

logger = logging.getLogger(__name__)

# Set FRONTEND_ONLY to true for OAuth tests to use HTTP mocking instead of direct DB calls
os.environ["FRONTEND_ONLY"] = "true"

class TestGoogleOAuth:
    """Comprehensive tests for Google OAuth functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        from surveychat_app.state import AppState
        state = AppState()
        return state
    
    @pytest.fixture
    def mock_settings(self):
        """Mock Google OAuth settings"""
        with patch.object(settings, 'GOOGLE_CLIENT_ID', 'test_client_id'), \
             patch.object(settings, 'GOOGLE_CLIENT_SECRET', 'test_client_secret'), \
             patch.object(settings, 'GOOGLE_REDIRECT_URI', 'http://localhost:8000/callback'):
            yield
    
    @patch('surveychat_app.state.generate_token')
    def test_google_login_initiates_oauth_flow(self, mock_generate_token, app_state, mock_settings):
        """Test that Google login properly initiates OAuth flow"""
        mock_generate_token.return_value = 'mock_state_token'
        
        # Set testing mode to prevent browser opening
        import os
        os.environ["TESTING"] = "true"
        
        app_state.google_login()
        
        assert app_state.oauth_in_progress == True
        assert app_state.oauth_state == 'mock_state_token'
        assert app_state.auth_error == ""
        assert "authentication completion" in app_state.status_message
        # Browser should not open in testing mode
        logger.info("✅ OAuth initiation test passed")
    
    def test_google_login_fails_without_credentials(self, app_state):
        """Test that Google login fails when credentials are not configured"""
        # Mock environment variables to use unconfigured values
        with patch.dict(os.environ, {
            'GOOGLE_CLIENT_ID': 'YOUR_GOOGLE_CLIENT_ID',
            'GOOGLE_CLIENT_SECRET': 'YOUR_GOOGLE_CLIENT_SECRET'
        }):
            app_state.google_login()
        
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        assert "Google OAuth not configured" in app_state.auth_error
        logger.info("✅ OAuth credential validation test passed")
    
    @patch('surveychat_app.state.generate_token')
    def test_google_login_prevents_multiple_flows(self, mock_generate_token, app_state, mock_settings):
        """Test that multiple OAuth flows are prevented"""
        mock_generate_token.return_value = 'mock_state_token'
        
        # Set testing mode to prevent browser opening
        import os
        os.environ["TESTING"] = "true"
        
        # Start first OAuth flow
        app_state.google_login()
        assert app_state.oauth_in_progress == True
        
        # Try to start second OAuth flow
        app_state.google_login()
        assert "OAuth already in progress" in app_state.auth_error
        logger.info("✅ Multiple OAuth prevention test passed")
    
    @patch('requests.post')
    @patch('requests.get')
    @patch('surveychat_app.db.session.get_db')
    @patch('surveychat_app.services.user_service.get_or_create_oauth_user')
    @patch('surveychat_app.core.security.create_access_token')
    @patch('surveychat_app.core.security.create_refresh_token')
    def test_handle_google_callback_success(self, mock_create_refresh_token, mock_create_access_token, mock_get_or_create_oauth_user, mock_get_db, mock_get, mock_post, app_state, mock_settings):
        """Test successful Google OAuth callback handling"""
        # Setup initial OAuth state
        app_state.oauth_state = 'test_state'
        app_state.oauth_in_progress = True
        
        # Mock token exchange response
        mock_token_response = MagicMock()
        mock_token_response.json.return_value = {
            'access_token': 'google_access_token',
            'refresh_token': 'google_refresh_token'
        }
        mock_token_response.raise_for_status.return_value = None
        
        # Mock user info response
        mock_user_response = MagicMock()
        mock_user_response.json.return_value = {
            'email': 'test@example.com',
            'name': 'Test User',
            'id': '12345'
        }
        mock_user_response.raise_for_status.return_value = None
        
        # Mock backend auth response
        mock_auth_response = MagicMock()
        mock_auth_response.json.return_value = {
            'access_token': 'backend_access_token',
            'refresh_token': 'backend_refresh_token'
        }
        mock_auth_response.raise_for_status.return_value = None
        
        # Mock database components that OAuth code uses directly
        mock_db_session = MagicMock()
        mock_get_db.return_value = iter([mock_db_session])  # get_db() returns generator
        
        mock_db_user = MagicMock()
        mock_db_user.email = 'test@example.com'
        mock_get_or_create_oauth_user.return_value = mock_db_user
        
        mock_create_access_token.return_value = 'mock_jwt_access_token'
        mock_create_refresh_token.return_value = 'mock_jwt_refresh_token'
        
        # Setup mock returns
        mock_post.side_effect = [mock_token_response, mock_auth_response]
        mock_get.return_value = mock_user_response
        
        app_state.handle_google_callback('auth_code', 'test_state')
        
        assert app_state.is_authenticated == True
        assert app_state.user_email == 'test@example.com'
        assert app_state.access_token == 'mock_jwt_access_token'
        assert app_state.refresh_token == 'mock_jwt_refresh_token'
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        logger.info("✅ OAuth callback success test passed")
    
    def test_handle_google_callback_invalid_state(self, app_state, mock_settings):
        """Test that invalid OAuth state is rejected"""
        app_state.oauth_state = 'correct_state'
        app_state.oauth_in_progress = True
        
        app_state.handle_google_callback('auth_code', 'wrong_state')
        
        assert "Invalid OAuth state" in app_state.auth_error
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        logger.info("✅ OAuth state validation test passed")
    
    @patch('requests.post')
    def test_handle_google_callback_token_exchange_failure(self, mock_post, app_state, mock_settings):
        """Test handling of token exchange failures"""
        app_state.oauth_state = 'test_state'
        app_state.oauth_in_progress = True
        
        # Mock failed token exchange
        mock_post.side_effect = Exception("Token exchange failed")
        
        app_state.handle_google_callback('auth_code', 'test_state')
        
        assert "Google OAuth callback error" in app_state.auth_error
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        logger.info("✅ OAuth token exchange failure test passed")
    
    def test_cancel_google_oauth(self, app_state):
        """Test cancelling ongoing OAuth flow"""
        app_state.oauth_state = 'test_state'
        app_state.oauth_in_progress = True
        
        app_state.cancel_google_oauth()
        
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        assert "Google OAuth cancelled" in app_state.status_message
        logger.info("✅ OAuth cancellation test passed")
    
    def test_cancel_google_oauth_when_none_in_progress(self, app_state):
        """Test cancelling OAuth when none is in progress"""
        app_state.oauth_in_progress = False
        app_state.oauth_state = None
        
        app_state.cancel_google_oauth()
        
        # Should not raise error, just log warning
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        logger.info("✅ OAuth cancellation when none in progress test passed")
    
    @patch('requests.post')
    @patch('surveychat_app.db.session.get_db')
    @patch('surveychat_app.services.user_service.get_or_create_oauth_user')
    @patch('surveychat_app.core.security.create_access_token')
    @patch('surveychat_app.core.security.create_refresh_token')
    def test_simulate_google_callback_for_testing(self, mock_create_refresh_token, mock_create_access_token, mock_get_or_create_oauth_user, mock_get_db, mock_post, app_state, mock_settings):
        """Test simulating Google OAuth callback for testing"""
        app_state.oauth_state = 'test_state'
        app_state.oauth_in_progress = True
        
        # Mock backend auth response
        mock_auth_response = MagicMock()
        mock_auth_response.json.return_value = {
            'access_token': 'backend_access_token',
            'refresh_token': 'backend_refresh_token'
        }
        mock_auth_response.raise_for_status.return_value = None
        mock_post.return_value = mock_auth_response
        
        # Mock database components for simulation
        mock_db_session = MagicMock()
        mock_get_db.return_value = iter([mock_db_session])
        
        mock_db_user = MagicMock()
        mock_db_user.email = 'test@simulation.com'
        mock_get_or_create_oauth_user.return_value = mock_db_user
        
        mock_create_access_token.return_value = 'mock_simulation_access_token'
        mock_create_refresh_token.return_value = 'mock_simulation_refresh_token'
        
        app_state.simulate_google_callback('test@simulation.com')
        
        assert app_state.is_authenticated == True
        assert app_state.user_email == 'test@simulation.com'
        assert app_state.access_token == 'mock_simulation_access_token'
        assert app_state.refresh_token == 'mock_simulation_refresh_token'
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        logger.info("✅ OAuth simulation test passed")
    
    def test_simulate_google_callback_without_oauth_in_progress(self, app_state):
        """Test that simulation fails when no OAuth is in progress"""
        app_state.oauth_in_progress = False
        
        app_state.simulate_google_callback('test@simulation.com')
        
        assert "No OAuth flow in progress" in app_state.auth_error
        logger.info("✅ OAuth simulation without flow test passed")
    
    def test_check_google_oauth_status(self, app_state):
        """Test checking OAuth status"""
        # No OAuth in progress
        assert app_state.check_google_oauth_status() == True
        
        # OAuth in progress
        app_state.oauth_in_progress = True
        app_state.oauth_state = 'test_state'
        assert app_state.check_google_oauth_status() == False
        
        # OAuth completed
        app_state.oauth_in_progress = False
        app_state.oauth_state = None
        assert app_state.check_google_oauth_status() == True
        logger.info("✅ OAuth status check test passed")
    
    @patch('requests.post')
    @patch('requests.get')
    @patch('surveychat_app.db.session.get_db')
    @patch('surveychat_app.services.user_service.get_or_create_oauth_user')
    @patch('surveychat_app.core.security.create_access_token')
    @patch('surveychat_app.core.security.create_refresh_token')
    def test_complete_google_login_with_backend_failure(self, mock_create_refresh_token, mock_create_access_token, mock_get_or_create_oauth_user, mock_get_db, mock_get, mock_post, app_state, mock_settings):
        """Test handling of backend authentication failure"""
        user_info = {
            'email': 'test@example.com',
            'name': 'Test User',
            'id': '12345'
        }
        google_tokens = {
            'access_token': 'google_access_token',
            'refresh_token': 'google_refresh_token'
        }
        
        # Mock database failure to simulate backend issues
        mock_get_db.side_effect = Exception("Database connection failed")
        
        app_state.complete_google_login(user_info, google_tokens)
        
        assert "Google OAuth failed" in app_state.auth_error
        assert "Database connection failed" in app_state.auth_error
        assert app_state.oauth_in_progress == False
        assert app_state.oauth_state == None
        logger.info("✅ Backend failure handling test passed")
    
    def test_oauth_state_variables_initialization(self, app_state):
        """Test that OAuth state variables are properly initialized"""
        assert app_state.oauth_state == None
        assert app_state.oauth_in_progress == False
        logger.info("✅ OAuth state initialization test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-vv", "--tb=short"]) 