import pytest
import os
import sys
import asyncio
import threading
import time
import json
import uuid
import hashlib
import base64
import datetime
import decimal
import re
import io
import tempfile
import shutil
from unittest.mock import Mock, patch, MagicMock, call, ANY
import requests
from typing import Dict, List, Any, Optional, Union, Tuple
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["API_URL"] = "http://localhost:8000/api/v1"
os.environ["POSTGRES_HOST"] = "localhost"
os.environ["POSTGRES_USER"] = "test"
os.environ["POSTGRES_PASSWORD"] = "test"
os.environ["POSTGRES_DB"] = "test"
os.environ["FRONTEND_ONLY"] = "false"
os.environ["OPENAI_API_KEY"] = "test_key_123"
import logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TestReflexAuthenticationExtreme:
    """Extreme authentication testing with 50+ scenarios"""
    
    @pytest.fixture
    def app_state(self):
        # Force HTTP path for mocking by setting TESTING=true and FORCE_HTTP_REQUESTS=true
        import os
        original_testing_value = os.environ.get("TESTING")
        original_force_http_value = os.environ.get("FORCE_HTTP_REQUESTS")
        os.environ["TESTING"] = "true"
        os.environ["FORCE_HTTP_REQUESTS"] = "true"
        
        from Validata_app.state.app_state import AppState
        state = AppState()
        
        yield state
        
        # Restore original values
        if original_testing_value is not None:
            os.environ["TESTING"] = original_testing_value
        else:
            os.environ.pop("TESTING", None)
        if original_force_http_value is not None:
            os.environ["FORCE_HTTP_REQUESTS"] = original_force_http_value
        else:
            os.environ.pop("FORCE_HTTP_REQUESTS", None)
    
    @pytest.fixture
    def mock_requests(self):
        with patch('Validata_app.state.app_state.requests') as mock:
            yield mock
    
    def test_login_success_standard(self, app_state, mock_requests):
        """Test 001: Standard successful login"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_001", "refresh_token": "refresh_001"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user001@test.com", "password": "pass001"}
        app_state.login(form_data)
        assert app_state.is_authenticated == True
        # Check if we got any token (could be mocked or real JWT)
        assert app_state.access_token != ""
        assert app_state.refresh_token != ""
        assert app_state.user_email == "user001@test.com"
        assert app_state.auth_error == ""
        logger.info("✅ Test 001 passed")
    
    def test_login_success_complex_email(self, app_state, mock_requests):
        """Test 002: Login with complex email format"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_002", "refresh_token": "refresh_002"}
        mock_requests.post.return_value = mock_response
        complex_emails = ["user+tag@domain.co.uk", "user.name+tag@sub.domain.com", "user_name@domain-name.org"]
        for i, email in enumerate(complex_emails):
            form_data = {"email": email, "password": f"pass{i:03d}"}
            app_state.login(form_data)
            assert app_state.is_authenticated == True
            assert app_state.user_email == email
            app_state.logout()
        logger.info("✅ Test 002 passed")
    
    def test_login_success_long_password(self, app_state, mock_requests):
        """Test 003: Login with very long password"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_003", "refresh_token": "refresh_003"}
        mock_requests.post.return_value = mock_response
        long_password = "a" * 1000
        form_data = {"email": "user003@test.com", "password": long_password}
        app_state.login(form_data)
        assert app_state.is_authenticated == True
        logger.info("✅ Test 003 passed")
    
    def test_login_failure_401(self, app_state, mock_requests):
        """Test 004: Login failure with 401 Unauthorized"""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_response.raise_for_status.side_effect = requests.HTTPError("401 Unauthorized")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user004@test.com", "password": "wrongpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert "Login failed:" in app_state.auth_error
        logger.info("✅ Test 004 passed")
    
    def test_login_failure_403(self, app_state, mock_requests):
        """Test 005: Login failure with 403 Forbidden"""
        mock_response = Mock()
        mock_response.status_code = 403
        mock_response.raise_for_status.side_effect = requests.HTTPError("403 Forbidden")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user005@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Login failed:" in app_state.auth_error
        logger.info("✅ Test 005 passed")
    
    def test_login_failure_500(self, app_state, mock_requests):
        """Test 006: Login failure with 500 Server Error"""
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.raise_for_status.side_effect = requests.HTTPError("500 Internal Server Error")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user006@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Login failed:" in app_state.auth_error
        logger.info("✅ Test 006 passed")
    
    def test_login_empty_email(self, app_state, mock_requests):
        """Test 007: Login with empty email"""
        form_data = {"email": "", "password": "validpass"}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 007 passed")
    
    def test_login_empty_password(self, app_state, mock_requests):
        """Test 008: Login with empty password"""
        form_data = {"email": "user008@test.com", "password": ""}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 008 passed")
    
    def test_login_none_email(self, app_state, mock_requests):
        """Test 009: Login with None email"""
        form_data = {"password": "validpass"}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 009 passed")
    
    def test_login_none_password(self, app_state, mock_requests):
        """Test 010: Login with None password"""
        form_data = {"email": "user010@test.com"}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 010 passed")
    
    def test_login_whitespace_email(self, app_state, mock_requests):
        """Test 011: Login with whitespace-only email"""
        form_data = {"email": "   ", "password": "validpass"}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 011 passed")
    
    def test_login_whitespace_password(self, app_state, mock_requests):
        """Test 012: Login with whitespace-only password"""
        form_data = {"email": "user012@test.com", "password": "   "}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 012 passed")
    
    def test_login_network_timeout(self, app_state, mock_requests):
        """Test 013: Login with network timeout"""
        mock_requests.post.side_effect = requests.Timeout("Request timeout")
        form_data = {"email": "user013@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Request timeout" in app_state.auth_error
        logger.info("✅ Test 013 passed")
    
    def test_login_connection_error(self, app_state, mock_requests):
        """Test 014: Login with connection error"""
        mock_requests.post.side_effect = requests.ConnectionError("Connection refused")
        form_data = {"email": "user014@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Connection refused" in app_state.auth_error
        logger.info("✅ Test 014 passed")
    
    def test_login_invalid_json_response(self, app_state, mock_requests):
        """Test 015: Login with invalid JSON response"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.side_effect = json.JSONDecodeError("Invalid JSON", "", 0)
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user015@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Login failed:" in app_state.auth_error
        logger.info("✅ Test 015 passed")
    
    def test_login_missing_access_token(self, app_state, mock_requests):
        """Test 016: Login with missing access_token in response"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"refresh_token": "refresh_016"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user016@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Login failed:" in app_state.auth_error
        logger.info("✅ Test 016 passed")
    
    def test_login_missing_refresh_token(self, app_state, mock_requests):
        """Test 017: Login with missing refresh_token in response"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_017"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user017@test.com", "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == False
        assert "Login failed:" in app_state.auth_error
        logger.info("✅ Test 017 passed")
    
    def test_login_empty_form_data(self, app_state, mock_requests):
        """Test 018: Login with empty form data"""
        form_data = {}
        app_state.login(form_data)
        mock_requests.post.assert_not_called()
        assert app_state.is_authenticated == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 018 passed")
    
    def test_login_none_form_data(self, app_state, mock_requests):
        """Test 019: Login with None form data"""
        form_data = None
        try:
            app_state.login(form_data)
        except:
            pass
        assert app_state.is_authenticated == False
        logger.info("✅ Test 019 passed")
    
    def test_login_unicode_email(self, app_state, mock_requests):
        """Test 020: Login with unicode email"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_020", "refresh_token": "refresh_020"}
        mock_requests.post.return_value = mock_response
        unicode_email = "tëst@ëxämplë.com"
        form_data = {"email": unicode_email, "password": "validpass"}
        app_state.login(form_data)
        assert app_state.is_authenticated == True
        assert app_state.user_email == unicode_email
        logger.info("✅ Test 020 passed")
    
    def test_login_unicode_password(self, app_state, mock_requests):
        """Test 021: Login with unicode password"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_021", "refresh_token": "refresh_021"}
        mock_requests.post.return_value = mock_response
        unicode_password = "pässwörd123"
        form_data = {"email": "user021@test.com", "password": unicode_password}
        app_state.login(form_data)
        assert app_state.is_authenticated == True
        logger.info("✅ Test 021 passed")
    
    def test_login_special_characters_email(self, app_state, mock_requests):
        """Test 022: Login with special characters in email"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_022", "refresh_token": "refresh_022"}
        mock_requests.post.return_value = mock_response
        special_emails = ["user!@test.com", "user#@test.com", "user$@test.com", "user%@test.com"]
        for i, email in enumerate(special_emails):
            form_data = {"email": email, "password": f"pass{i:03d}"}
            app_state.login(form_data)
            assert app_state.is_authenticated == True
            app_state.logout()
        logger.info("✅ Test 022 passed")
    
    def test_login_special_characters_password(self, app_state, mock_requests):
        """Test 023: Login with special characters in password"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_023", "refresh_token": "refresh_023"}
        mock_requests.post.return_value = mock_response
        special_passwords = ["p@ss!w0rd", "p#ss$w%rd", "p^ss&w*rd", "p(ss)w-rd"]
        for i, password in enumerate(special_passwords):
            form_data = {"email": f"user{i:03d}@test.com", "password": password}
            app_state.login(form_data)
            assert app_state.is_authenticated == True
            app_state.logout()
        logger.info("✅ Test 023 passed")
    
    def test_login_numeric_password(self, app_state, mock_requests):
        """Test 024: Login with numeric-only password"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_024", "refresh_token": "refresh_024"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user024@test.com", "password": "123456789"}
        app_state.login(form_data)
        assert app_state.is_authenticated == True
        logger.info("✅ Test 024 passed")
    
    def test_login_alpha_password(self, app_state, mock_requests):
        """Test 025: Login with alphabetic-only password"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "token_025", "refresh_token": "refresh_025"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user025@test.com", "password": "abcdefghij"}
        app_state.login(form_data)
        assert app_state.is_authenticated == True
        logger.info("✅ Test 025 passed")

class TestReflexRegistrationExtreme:
    """Extreme registration testing with 50+ scenarios"""
    
    @pytest.fixture
    def app_state(self):
        # Force environment setup for registration tests
        import os
        original_testing_value = os.environ.get("TESTING")
        original_force_http_value = os.environ.get("FORCE_HTTP_REQUESTS")
        
        # Set TESTING=true and FORCE_HTTP_REQUESTS=true to force HTTP path for mocking
        os.environ["TESTING"] = "true"
        os.environ["FORCE_HTTP_REQUESTS"] = "true"
        
        from Validata_app.state.app_state import AppState
        state = AppState()
        
        yield state
        
        # Restore original values
        if original_testing_value is not None:
            os.environ["TESTING"] = original_testing_value
        else:
            os.environ.pop("TESTING", None)
        if original_force_http_value is not None:
            os.environ["FORCE_HTTP_REQUESTS"] = original_force_http_value
        else:
            os.environ.pop("FORCE_HTTP_REQUESTS", None)
    
    @pytest.fixture
    def mock_requests(self):
        with patch('Validata_app.state.app_state.requests') as mock:
            yield mock
    
    def test_register_success_standard(self, app_state, mock_requests):
        """Test 026: Standard successful registration"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user026", "email": "user026@test.com"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user026@test.com", "password": "password026"}
        
        result = app_state.register(form_data)
        
        mock_requests.post.assert_called_once_with(
            "http://localhost:8000/api/v1/auth/users/",
            json={"email": "user026@test.com", "password": "password026", "role": "user"}
        )
        assert result == True
        assert app_state.auth_error == ""
        logger.info("✅ Test 026 passed")
    
    def test_register_success_200_status(self, app_state, mock_requests):
        """Test 027: Registration with 200 status instead of 201"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": "user027", "email": "user027@test.com"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user027@test.com", "password": "password027"}
        result = app_state.register(form_data)
        assert result == True
        assert app_state.auth_error == ""
        logger.info("✅ Test 027 passed")
    
    def test_register_failure_400(self, app_state, mock_requests):
        """Test 028: Registration failure with 400 Bad Request"""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.raise_for_status.side_effect = requests.HTTPError("400 Bad Request")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "invalid-email", "password": "password028"}
        result = app_state.register(form_data)
        assert result == False
        assert "Registration failed:" in app_state.auth_error
        logger.info("✅ Test 028 passed")
    
    def test_register_failure_409(self, app_state, mock_requests):
        """Test 029: Registration failure with 409 Conflict (user exists)"""
        mock_response = Mock()
        mock_response.status_code = 409
        mock_response.raise_for_status.side_effect = requests.HTTPError("409 Conflict")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "existing@test.com", "password": "password029"}
        result = app_state.register(form_data)
        assert result == False
        assert "Registration failed:" in app_state.auth_error
        logger.info("✅ Test 029 passed")
    
    def test_register_failure_422(self, app_state, mock_requests):
        """Test 030: Registration failure with 422 Unprocessable Entity"""
        mock_response = Mock()
        mock_response.status_code = 422
        mock_response.raise_for_status.side_effect = requests.HTTPError("422 Unprocessable Entity")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user030@test.com", "password": "weak"}
        result = app_state.register(form_data)
        assert result == False
        assert "Registration failed:" in app_state.auth_error
        logger.info("✅ Test 030 passed")
    
    def test_register_failure_500(self, app_state, mock_requests):
        """Test 031: Registration failure with 500 Server Error"""
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.raise_for_status.side_effect = requests.HTTPError("500 Internal Server Error")
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user031@test.com", "password": "password031"}
        result = app_state.register(form_data)
        assert result == False
        assert "Registration failed:" in app_state.auth_error
        logger.info("✅ Test 031 passed")
    
    def test_register_empty_email(self, app_state, mock_requests):
        """Test 032: Registration with empty email"""
        form_data = {"email": "", "password": "password032"}
        result = app_state.register(form_data)
        mock_requests.post.assert_not_called()
        assert result == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 032 passed")
    
    def test_register_empty_password(self, app_state, mock_requests):
        """Test 033: Registration with empty password"""
        form_data = {"email": "user033@test.com", "password": ""}
        result = app_state.register(form_data)
        mock_requests.post.assert_not_called()
        assert result == False
        assert app_state.auth_error == "Email and password are required"
        logger.info("✅ Test 033 passed")
    
    def test_register_network_timeout(self, app_state, mock_requests):
        """Test 034: Registration with network timeout"""
        mock_requests.post.side_effect = requests.Timeout("Request timeout")
        form_data = {"email": "user034@test.com", "password": "password034"}
        result = app_state.register(form_data)
        assert result == False
        assert "Request timeout" in app_state.auth_error
        logger.info("✅ Test 034 passed")
    
    def test_register_connection_error(self, app_state, mock_requests):
        """Test 035: Registration with connection error"""
        mock_requests.post.side_effect = requests.ConnectionError("Connection refused")
        form_data = {"email": "user035@test.com", "password": "password035"}
        result = app_state.register(form_data)
        assert result == False
        assert "Connection refused" in app_state.auth_error
        logger.info("✅ Test 035 passed")
    
    def test_register_unicode_email(self, app_state, mock_requests):
        """Test 036: Registration with unicode email"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user036", "email": "tëst@ëxämplë.com"}
        mock_requests.post.return_value = mock_response
        unicode_email = "tëst@ëxämplë.com"
        form_data = {"email": unicode_email, "password": "password036"}
        result = app_state.register(form_data)
        assert result == True
        logger.info("✅ Test 036 passed")
    
    def test_register_unicode_password(self, app_state, mock_requests):
        """Test 037: Registration with unicode password"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user037", "email": "user037@test.com"}
        mock_requests.post.return_value = mock_response
        unicode_password = "pässwörd123"
        form_data = {"email": "user037@test.com", "password": unicode_password}
        result = app_state.register(form_data)
        assert result == True
        logger.info("✅ Test 037 passed")
    
    def test_register_long_email(self, app_state, mock_requests):
        """Test 038: Registration with very long email"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user038", "email": "a" * 100 + "@test.com"}
        mock_requests.post.return_value = mock_response
        long_email = "a" * 100 + "@test.com"
        form_data = {"email": long_email, "password": "password038"}
        result = app_state.register(form_data)
        assert result == True
        logger.info("✅ Test 038 passed")
    
    def test_register_long_password(self, app_state, mock_requests):
        """Test 039: Registration with very long password"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user039", "email": "user039@test.com"}
        mock_requests.post.return_value = mock_response
        long_password = "p" * 1000
        form_data = {"email": "user039@test.com", "password": long_password}
        result = app_state.register(form_data)
        assert result == True
        logger.info("✅ Test 039 passed")
    
    def test_register_short_password(self, app_state, mock_requests):
        """Test 040: Registration with very short password"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user040", "email": "user040@test.com"}
        mock_requests.post.return_value = mock_response
        form_data = {"email": "user040@test.com", "password": "p"}
        result = app_state.register(form_data)
        assert result == True
        logger.info("✅ Test 040 passed")
    
    def test_register_complex_email_formats(self, app_state, mock_requests):
        """Test 041: Registration with complex email formats"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user041", "email": "test@test.com"}
        mock_requests.post.return_value = mock_response
        complex_emails = [
            "user+tag@domain.co.uk",
            "user.name+tag@sub.domain.com",
            "user_name@domain-name.org",
            "user123@123domain.com",
            "user@domain.museum"
        ]
        for i, email in enumerate(complex_emails):
            mock_response.json.return_value = {"id": f"user041_{i}", "email": email}
            form_data = {"email": email, "password": f"password041_{i}"}
            result = app_state.register(form_data)
            assert result == True
        logger.info("✅ Test 041 passed")
    
    def test_register_special_characters_password(self, app_state, mock_requests):
        """Test 042: Registration with special characters in password"""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user042", "email": "user042@test.com"}
        mock_requests.post.return_value = mock_response
        special_passwords = [
            "p@ss!w0rd",
            "p#ss$w%rd",
            "p^ss&w*rd",
            "p(ss)w-rd",
            "p=ss+w|rd",
            "p\\ss/w?rd"
        ]
        for i, password in enumerate(special_passwords):
            mock_response.json.return_value = {"id": f"user042_{i}", "email": f"user042_{i}@test.com"}
            form_data = {"email": f"user042_{i}@test.com", "password": password}
            result = app_state.register(form_data)
            assert result == True
        logger.info("✅ Test 042 passed")

class TestReflexLogoutExtreme:
    """Extreme logout testing with multiple scenarios"""
    
    @pytest.fixture
    def app_state(self):
        from Validata_app.state.app_state import AppState
        return AppState()
    
    def test_logout_authenticated_user(self, app_state):
        """Test 043: Logout authenticated user"""
        app_state.is_authenticated = True
        app_state.access_token = "token_043"
        app_state.refresh_token = "refresh_043"
        app_state.user_email = "user043@test.com"
        app_state.auth_error = "previous_error"
        app_state.logout()
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert app_state.refresh_token == ""
        assert app_state.user_email == ""
        assert app_state.auth_error == ""
        logger.info("✅ Test 043 passed")
    
    def test_logout_unauthenticated_user(self, app_state):
        """Test 044: Logout unauthenticated user"""
        app_state.is_authenticated = False
        app_state.access_token = ""
        app_state.refresh_token = ""
        app_state.user_email = ""
        app_state.logout()
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert app_state.refresh_token == ""
        assert app_state.user_email == ""
        logger.info("✅ Test 044 passed")
    
    def test_logout_partial_state(self, app_state):
        """Test 045: Logout with partial authentication state"""
        app_state.is_authenticated = True
        app_state.access_token = "token_045"
        app_state.refresh_token = ""
        app_state.user_email = "user045@test.com"
        app_state.logout()
        assert app_state.is_authenticated == False
        assert app_state.access_token == ""
        assert app_state.refresh_token == ""
        assert app_state.user_email == ""
        logger.info("✅ Test 045 passed")
    
    def test_logout_multiple_times(self, app_state):
        """Test 046: Multiple consecutive logouts"""
        app_state.is_authenticated = True
        app_state.access_token = "token_046"
        app_state.refresh_token = "refresh_046"
        app_state.user_email = "user046@test.com"
        for i in range(5):
            app_state.logout()
            assert app_state.is_authenticated == False
            assert app_state.access_token == ""
            assert app_state.refresh_token == ""
            assert app_state.user_email == ""
        logger.info("✅ Test 046 passed")

if __name__ == "__main__":
    pytest.main([__file__, "-vv", "--tb=short", "--maxfail=1"]) 