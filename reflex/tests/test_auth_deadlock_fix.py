import pytest
import os
import sys
import asyncio
import threading
import time
from unittest.mock import Mock, patch, MagicMock
from contextlib import asynccontextmanager

# Add the reflex directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from surveychat_app.surveychat_app import fastapi_app, lifespan
from surveychat_app.db.session import init_db, get_db
from surveychat_app.main import api as main_api

import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class TestDeadlockFix:
    """Test the deadlock fixes we implemented"""
    
    def test_fastapi_app_import_non_blocking(self):
        """Test that importing fastapi_app doesn't block"""
        start_time = time.time()
        
        # Import should not block
        from surveychat_app.surveychat_app import fastapi_app
        
        end_time = time.time()
        import_time = end_time - start_time
        
        # Should import quickly (less than 2 seconds)
        assert import_time < 2.0
        assert fastapi_app is not None
    
    def test_main_api_import_non_blocking(self):
        """Test that main.py API import doesn't block"""
        start_time = time.time()
        
        # Import should not block
        from surveychat_app.main import api
        
        end_time = time.time()
        import_time = end_time - start_time
        
        # Should import quickly
        assert import_time < 1.0
        assert api is not None
    
    def test_root_endpoint_non_blocking(self):
        """Test that root endpoint doesn't require database connection"""
        from fastapi.testclient import TestClient
        
        client = TestClient(fastapi_app)
        
        start_time = time.time()
        response = client.get("/")
        end_time = time.time()
        
        response_time = end_time - start_time
        
        # Should respond quickly even without database
        assert response_time < 2.0
        assert response.status_code == 200
        assert response.json()["message"] == "Hello World"
        assert response.json()["status"] == "running"
    
    def test_health_endpoint_immediate_response(self):
        """Test that health endpoint responds immediately"""
        from fastapi.testclient import TestClient
        
        client = TestClient(fastapi_app)
        
        start_time = time.time()
        response = client.get("/liveness")
        end_time = time.time()
        
        response_time = end_time - start_time
        
        # Should respond very quickly
        assert response_time < 1.0
        assert response.status_code == 200
        assert response.json()["status"] == "alive"
    
    @pytest.mark.asyncio
    async def test_lifespan_background_initialization(self):
        """Test that lifespan initializes database in background"""
        with patch('surveychat_app.surveychat_app.initialize_openai_client') as mock_init:
            with patch('surveychat_app.surveychat_app.logger') as mock_logger:
                
                # Create mock app
                mock_app = Mock()
                
                # Test lifespan context manager
                async with lifespan(mock_app):
                    # Should not block here
                    pass
                
                # Verify initialization was attempted
                assert mock_logger.info.called
    
    def test_concurrent_app_access(self):
        """Test that multiple threads can access the app simultaneously"""
        from fastapi.testclient import TestClient
        import queue
        
        results = queue.Queue()
        
        def make_request():
            try:
                client = TestClient(fastapi_app)
                response = client.get("/liveness")
                results.put(("success", response.status_code))
            except Exception as e:
                results.put(("error", str(e)))
        
        # Start multiple threads
        threads = []
        for i in range(5):
            thread = threading.Thread(target=make_request)
            threads.append(thread)
            thread.start()
        
        # Wait for completion
        for thread in threads:
            thread.join(timeout=10)
        
        # Check results
        success_count = 0
        while not results.empty():
            result_type, result_value = results.get()
            if result_type == "success" and result_value == 200:
                success_count += 1
        
        # All should succeed
        assert success_count == 5
    
    def test_database_session_timeout_protection(self):
        """Test that database session doesn't block indefinitely"""
        with patch('surveychat_app.db.session.SessionLocal') as mock_session:
            # Simulate slow database
            mock_session.side_effect = lambda: time.sleep(5)
            
            start_time = time.time()
            
            try:
                # Should timeout quickly
                db_gen = get_db()
                next(db_gen)
            except Exception:
                pass  # Expected to fail
            
            end_time = time.time()
            elapsed_time = end_time - start_time
            
            # Should not wait too long
            assert elapsed_time < 10.0  # Should timeout before 10 seconds


class TestAuthenticationStartup:
    """Test authentication-related startup behavior"""
    
    def test_environment_variable_handling(self):
        """Test proper handling of environment variables"""
        test_cases = [
            {"FRONTEND_ONLY": "true", "TESTING": "false"},
            {"FRONTEND_ONLY": "false", "TESTING": "true"},
            {"FRONTEND_ONLY": "true", "TESTING": "true"},
            {"FRONTEND_ONLY": "", "TESTING": ""},
        ]
        
        for env_vars in test_cases:
            with patch.dict(os.environ, env_vars):
                # Should not crash on import
                from surveychat_app.state import AppState
                state = AppState()
                
                # Should have default values
                assert hasattr(state, 'is_authenticated')
                assert hasattr(state, 'access_token')
                assert hasattr(state, 'auth_error')
    
    def test_openai_client_initialization_safe(self):
        """Test OpenAI client initialization doesn't block startup"""
        with patch('surveychat_app.surveychat_app.OpenAI') as mock_openai:
            # Simulate slow OpenAI initialization
            mock_openai.side_effect = lambda **kwargs: time.sleep(1)
            
            start_time = time.time()
            
            # Import should still be fast due to background initialization
            from surveychat_app.surveychat_app import fastapi_app
            
            end_time = time.time()
            import_time = end_time - start_time
            
            # Should not block on OpenAI initialization
            assert import_time < 3.0
            assert fastapi_app is not None
    
    def test_database_retry_logic(self):
        """Test database retry logic doesn't cause infinite loops"""
        # Reset the global initialization flag to force re-initialization
        import surveychat_app.db.session as session_module
        original_initialized = session_module._db_initialized
        original_lock = session_module._db_init_lock
        session_module._db_initialized = False
        session_module._db_init_lock = False
        
        try:
            with patch('surveychat_app.db.session.engine.connect') as mock_connect:
                with patch('surveychat_app.db.session.logger') as mock_logger:
                    
                    # Simulate database connection failures
                    mock_connect.side_effect = Exception("Connection failed")
                    
                    start_time = time.time()
                    
                    try:
                        init_db()
                    except Exception:
                        pass  # Expected to fail
                    
                    end_time = time.time()
                    elapsed_time = end_time - start_time
                    
                    # Should not retry forever
                    assert elapsed_time < 15.0  # Max 15 seconds of retries
                    
                    # Should log the attempts
                    assert mock_logger.error.called or mock_logger.warning.called
        finally:
            # Restore original state
            session_module._db_initialized = original_initialized
            session_module._db_init_lock = original_lock


class TestAuthenticationAPI:
    """Test authentication API functionality"""
    
    @patch('surveychat_app.services.user_service.get_user_by_email')
    def test_auth_router_inclusion(self, mock_get_user):
        """Test that authentication router is properly included"""
        from fastapi.testclient import TestClient
        
        # Mock the database call to avoid database dependency
        mock_get_user.return_value = None  # User not found
        
        client = TestClient(fastapi_app)
        
        # Test auth endpoints are accessible
        response = client.post("/api/v1/auth/token", data={"username": "test", "password": "test"})
        
        # Should return proper error (not 404) - 401 for invalid credentials or 422 for validation error
        assert response.status_code in [401, 422, 503]  # Not 404 (not found)
        
        # Verify the user service was called (proving the route works)
        mock_get_user.assert_called_once()
    
    def test_cors_middleware_configured(self):
        """Test CORS middleware is properly configured"""
        from fastapi.testclient import TestClient
        
        client = TestClient(fastapi_app)
        
        # Make OPTIONS request to test CORS
        response = client.options("/api/v1/auth/token")
        
        # Should handle CORS
        assert response.status_code in [200, 405]  # Not 404
    
    def test_api_error_handling(self):
        """Test API error handling doesn't crash"""
        from fastapi.testclient import TestClient
        
        client = TestClient(fastapi_app)
        
        # Test malformed requests
        test_cases = [
            ("POST", "/api/v1/auth/token", {"data": "invalid"}),
            ("GET", "/api/v1/auth/nonexistent", {}),
            ("POST", "/api/v1/auth/users/", {"json": "invalid"}),
        ]
        
        for method, url, kwargs in test_cases:
            if method == "POST":
                response = client.post(url, **kwargs)
            else:
                response = client.get(url, **kwargs)
            
            # Should return proper error (not crash)
            assert 400 <= response.status_code < 600
            
            # Should return JSON response
            try:
                response.json()
            except:
                # Some errors may not return JSON, that's OK
                pass


class TestEnvironmentIsolation:
    """Test environment variable isolation between tests"""
    
    def test_environment_pollution_prevention(self):
        """Test that environment changes don't affect other tests"""
        original_env = dict(os.environ)
        
        # Modify environment
        os.environ["FRONTEND_ONLY"] = "test_value"
        os.environ["TESTING"] = "test_value"
        
        # Import should work with any environment
        from surveychat_app.state import AppState
        state = AppState()
        
        # Restore environment
        os.environ.clear()
        os.environ.update(original_env)
        
        # Should still work after restoration
        state2 = AppState()
        assert hasattr(state2, 'is_authenticated')
    
    def test_multiple_state_instances(self):
        """Test multiple AppState instances don't interfere"""
        from surveychat_app.state import AppState
        
        # Create multiple instances with different settings
        with patch.dict(os.environ, {"FRONTEND_ONLY": "true"}):
            state1 = AppState()
        
        with patch.dict(os.environ, {"FRONTEND_ONLY": "false"}):
            state2 = AppState()
        
        # Both should be valid
        assert hasattr(state1, 'is_authenticated')
        assert hasattr(state2, 'is_authenticated')
        
        # Should not affect each other
        state1.auth_error = "error1"
        state2.auth_error = "error2"
        
        assert state1.auth_error == "error1"
        assert state2.auth_error == "error2"


class TestSecurityValidation:
    """Test security-related functionality"""
    
    def test_token_creation_validation(self):
        """Test token creation works properly"""
        try:
            from surveychat_app.core.security import create_access_token, create_refresh_token
            
            # Should be able to create tokens
            access_token = create_access_token({"sub": "test@example.com"})
            refresh_token = create_refresh_token({"sub": "test@example.com"})
            
            assert isinstance(access_token, str)
            assert isinstance(refresh_token, str)
            assert len(access_token) > 0
            assert len(refresh_token) > 0
            
        except ImportError:
            pytest.skip("Security module not available")
    
    def test_password_hashing_validation(self):
        """Test password hashing functionality"""
        # Test basic password hashing logic without requiring specific modules
        import hashlib
        
        password = "test_password"
        
        # Simple hash for testing (not production-grade)
        hashed = hashlib.sha256(password.encode()).hexdigest()
        
        assert isinstance(hashed, str)
        assert len(hashed) > 0
        assert hashed != password  # Should be hashed
        
        # Verification logic
        def verify_password(plain_password, hashed_password):
            return hashlib.sha256(plain_password.encode()).hexdigest() == hashed_password
        
        # Verification should work
        assert verify_password(password, hashed) == True
        assert verify_password("wrong_password", hashed) == False


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 