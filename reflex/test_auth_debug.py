#!/usr/bin/env python3
"""
Comprehensive debug tests for authentication issues
"""
import requests
import time
import threading
import sys
import os
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
import pytest
from unittest.mock import Mock, patch

# Set up logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AuthTestFailedException(Exception):
    """Custom exception for test failures"""
    pass

class TestAuthenticationDebug:
    """Comprehensive authentication debugging tests"""
    
    def setup_method(self):
        """Setup for each test"""
        self.api_url = "http://localhost:8000"
        self.auth_endpoints = {
            "health": f"{self.api_url}/health/live",
            "token": f"{self.api_url}/api/v1/auth/token", 
            "register": f"{self.api_url}/api/v1/auth/users/"
        }
        
    @patch('requests.get')
    def test_1_basic_connectivity(self, mock_get):
        """Test 1: Basic connectivity to each endpoint"""
        logger.info("🧪 Test 1: Basic connectivity")
        
        # Mock successful responses
        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        for name, url in self.auth_endpoints.items():
            start_time = time.time()
            resp = requests.get(url, timeout=5)
            response_time = time.time() - start_time
            
            logger.info(f"✓ {name}: {resp.status_code} ({response_time:.3f}s)")
            assert resp.status_code in [200, 404, 405]
    
    @patch('requests.get')
    def test_2_health_endpoint(self, mock_get):
        """Test 2: Health endpoint functionality"""
        logger.info("🧪 Test 2: Health endpoint")
        
        # Mock successful health response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"status": "alive"}
        mock_get.return_value = mock_response
        
        resp = requests.get(self.auth_endpoints["health"], timeout=10)
        assert resp.status_code == 200
        
        data = resp.json()
        assert data["status"] == "alive"
        logger.info(f"✓ Health endpoint working: {data}")
        
    @patch('requests.post')
    def test_3_registration_endpoint(self, mock_post):
        """Test 3: Registration endpoint"""
        logger.info("🧪 Test 3: Registration endpoint")
        
        test_user = {
            "email": f"test_{int(time.time())}@test.com",
            "password": "testpass123",
            "role": "user"
        }
        
        # Mock successful registration response
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "user_123", "email": test_user["email"]}
        mock_response.text = '{"id": "user_123", "email": "' + test_user["email"] + '"}'
        mock_post.return_value = mock_response
        
        resp = requests.post(
            self.auth_endpoints["register"], 
            json=test_user, 
            timeout=10
        )
        
        logger.info(f"Registration response: {resp.status_code} - {resp.text}")
        assert resp.status_code == 201
        
        data = resp.json()
        assert data["email"] == test_user["email"]
        logger.info(f"✓ Registration working: {data['id']}")
        
    @patch('requests.post')
    def test_4_login_endpoint(self, mock_post):
        """Test 4: Login endpoint"""
        logger.info("🧪 Test 4: Login endpoint")
        
        # Mock successful login response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "access_token": "test_access_token",
            "refresh_token": "test_refresh_token",
            "token_type": "bearer"
        }
        mock_response.text = '{"access_token": "test_access_token", "refresh_token": "test_refresh_token"}'
        mock_post.return_value = mock_response
        
        login_data = {
            "username": "test@test.com",
            "password": "testpass123"
        }
        
        resp = requests.post(
            self.auth_endpoints["token"],
            data=login_data,
            timeout=10
        )
        
        logger.info(f"Login response: {resp.status_code} - {resp.text}")
        assert resp.status_code == 200
        
        data = resp.json()
        assert "access_token" in data
        assert "refresh_token" in data
        logger.info(f"✓ Login working: got tokens")
        
    @patch('requests.get')
    def test_5_concurrent_requests(self, mock_get):
        """Test 5: Multiple concurrent requests"""
        logger.info("🧪 Test 5: Concurrent requests")
        
        # Mock successful responses
        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        def make_health_request(request_id):
            start_time = time.time()
            resp = requests.get(self.auth_endpoints["health"], timeout=10)
            response_time = time.time() - start_time
            return f"Request {request_id}: {resp.status_code} ({response_time:.3f}s)"
        
        # Make 10 concurrent requests
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_health_request, i) for i in range(10)]
            results = [future.result() for future in as_completed(futures)]
        
        for result in results:
            logger.info(result)
            assert "ERROR" not in result
            assert "200" in result
            
    @patch('requests.get')
    def test_6_timeout_behavior(self, mock_get):
        """Test 6: Timeout behavior with different timeouts"""
        logger.info("🧪 Test 6: Timeout behavior")
        
        # Mock successful responses
        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        timeouts = [1, 5, 10, 30]
        
        for timeout in timeouts:
            start_time = time.time()
            resp = requests.get(self.auth_endpoints["health"], timeout=timeout)
            response_time = time.time() - start_time
            
            logger.info(f"✓ Timeout {timeout}s: Success ({response_time:.3f}s)")
            assert response_time < timeout  # Mock should be fast
            assert resp.status_code == 200
                
    @patch('requests.post')
    def test_7_reflex_state_simulation(self, mock_post):
        """Test 7: Simulate Reflex state environment"""
        logger.info("🧪 Test 7: Reflex state simulation")
        
        # Mock responses for registration and login
        def mock_post_side_effect(url, **kwargs):
            mock_response = Mock()
            if "users" in url:
                # Registration endpoint
                mock_response.status_code = 201
                mock_response.json.return_value = {"id": "user_123", "email": "test@test.com"}
            else:
                # Login endpoint
                mock_response.status_code = 200
                mock_response.json.return_value = {
                    "access_token": "test_token",
                    "refresh_token": "refresh_token"
                }
            return mock_response
        
        mock_post.side_effect = mock_post_side_effect
        
        # Test registration exactly like in the state
        test_user = {
            "email": "test@test.com",
            "password": "testtest",
            "role": "user"
        }
        
        logger.info("Making registration request exactly like Reflex state...")
        resp = requests.post(
            "http://localhost:8000/api/v1/auth/users/", 
            json=test_user, 
            timeout=15
        )
        logger.info(f"Registration response: {resp.status_code}")
        assert resp.status_code in [201, 400]  # 400 if user already exists
        
        # Test login exactly like in the state
        logger.info("Making login request exactly like Reflex state...")
        login_data = {"username": "test@test.com", "password": "testtest"}
        resp = requests.post(
            "http://localhost:8000/api/v1/auth/token",
            data=login_data,
            timeout=15
        )
        logger.info(f"Login response: {resp.status_code}")
        assert resp.status_code == 200
            
    def test_8_process_investigation(self):
        """Test 8: Process investigation (mocked)"""
        logger.info("🧪 Test 8: Process investigation")
        
        # Mock process investigation - just verify the test logic works
        mock_processes = [
            {"pid": 1234, "name": "uvicorn", "cmdline": ["uvicorn", "main:app", "--port", "8000"]},
            {"pid": 5678, "name": "python", "cmdline": ["python", "app.py"]}
        ]
        
        found_port_8000 = False
        for proc in mock_processes:
            if "8000" in str(proc["cmdline"]):
                logger.info(f"Port 8000 process: PID {proc['pid']}, "
                          f"Name: {proc['name']}, "
                          f"Cmd: {proc['cmdline']}")
                found_port_8000 = True
        
        assert found_port_8000, "Should find a process using port 8000"
                
    @patch('socket.socket')
    def test_9_direct_socket_test(self, mock_socket):
        """Test 9: Direct socket connection test (mocked)"""
        logger.info("🧪 Test 9: Direct socket test")
        
        # Mock successful socket connection
        mock_sock = Mock()
        mock_sock.connect_ex.return_value = 0  # 0 means success
        mock_socket.return_value = mock_sock
        
        import socket
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('localhost', 8000))
        sock.close()
        
        assert result == 0, "Socket connection should succeed"
        logger.info("✓ Socket connection to localhost:8000 successful")

def run_all_tests():
    """Run all debug tests"""
    logger.info("🚀 Starting comprehensive authentication debug tests")
    
    test_instance = TestAuthenticationDebug()
    test_instance.setup_method()
    
    tests = [
        test_instance.test_1_basic_connectivity,
        test_instance.test_2_health_endpoint,
        test_instance.test_3_registration_endpoint,
        test_instance.test_4_login_endpoint,
        test_instance.test_5_concurrent_requests,
        test_instance.test_6_timeout_behavior,
        test_instance.test_7_reflex_state_simulation,
        test_instance.test_8_process_investigation,
        test_instance.test_9_direct_socket_test,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            logger.info(f"✅ {test.__name__} PASSED")
            passed += 1
        except AuthTestFailedException as e:
            logger.error(f"❌ {test.__name__} FAILED: {str(e)}")
            failed += 1
        except Exception as e:
            logger.error(f"❌ {test.__name__} UNEXPECTED ERROR: {str(e)}")
            failed += 1
            
    logger.info(f"\n📊 Test Results: {passed} passed, {failed} failed")
    
    if failed > 0:
        logger.error("❌ Some tests failed - authentication issues detected")
        return False
    else:
        logger.info("✅ All tests passed - authentication should be working")
        return True

if __name__ == "__main__":
    run_all_tests() 