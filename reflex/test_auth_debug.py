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

# Add the app to path
sys.path.insert(0, '/app')

# Set up logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TestFailedException(Exception):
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
        
    def test_1_basic_connectivity(self):
        """Test 1: Basic connectivity to each endpoint"""
        logger.info("🧪 Test 1: Basic connectivity")
        
        for name, url in self.auth_endpoints.items():
            try:
                start_time = time.time()
                resp = requests.get(url, timeout=5)
                response_time = time.time() - start_time
                
                logger.info(f"✓ {name}: {resp.status_code} ({response_time:.3f}s)")
                if resp.status_code not in [200, 404, 405]:
                    raise TestFailedException(f"{name} endpoint not responding")
                
            except TestFailedException:
                raise
            except Exception as e:
                logger.error(f"✗ {name}: {str(e)}")
                raise TestFailedException(f"Basic connectivity failed for {name}: {e}")
    
    def test_2_health_endpoint(self):
        """Test 2: Health endpoint functionality"""
        logger.info("🧪 Test 2: Health endpoint")
        
        resp = requests.get(self.auth_endpoints["health"], timeout=10)
        if resp.status_code != 200:
            raise TestFailedException(f"Health endpoint returned {resp.status_code}")
        
        data = resp.json()
        if data["status"] != "alive":
            raise TestFailedException(f"Health endpoint status: {data}")
        logger.info(f"✓ Health endpoint working: {data}")
        
    def test_3_registration_endpoint(self):
        """Test 3: Registration endpoint"""
        logger.info("🧪 Test 3: Registration endpoint")
        
        test_user = {
            "email": f"test_{int(time.time())}@test.com",
            "password": "testpass123",
            "role": "user"
        }
        
        resp = requests.post(
            self.auth_endpoints["register"], 
            json=test_user, 
            timeout=10
        )
        
        logger.info(f"Registration response: {resp.status_code} - {resp.text}")
        if resp.status_code != 201:
            raise TestFailedException(f"Registration failed: {resp.status_code} - {resp.text}")
        
        data = resp.json()
        if data["email"] != test_user["email"]:
            raise TestFailedException(f"Email mismatch: {data}")
        logger.info(f"✓ Registration working: {data['id']}")
        
        return test_user
        
    def test_4_login_endpoint(self):
        """Test 4: Login endpoint"""
        logger.info("🧪 Test 4: Login endpoint")
        
        # First register a user
        test_user = self.test_3_registration_endpoint()
        
        # Then try to log in
        login_data = {
            "username": test_user["email"],
            "password": test_user["password"]
        }
        
        resp = requests.post(
            self.auth_endpoints["token"],
            data=login_data,
            timeout=10
        )
        
        logger.info(f"Login response: {resp.status_code} - {resp.text}")
        if resp.status_code != 200:
            raise TestFailedException(f"Login failed: {resp.status_code} - {resp.text}")
        
        data = resp.json()
        if "access_token" not in data:
            raise TestFailedException(f"No access_token in response: {data}")
        if "refresh_token" not in data:
            raise TestFailedException(f"No refresh_token in response: {data}")
        logger.info(f"✓ Login working: got tokens")
        
    def test_5_concurrent_requests(self):
        """Test 5: Multiple concurrent requests"""
        logger.info("🧪 Test 5: Concurrent requests")
        
        def make_health_request(request_id):
            try:
                start_time = time.time()
                resp = requests.get(self.auth_endpoints["health"], timeout=10)
                response_time = time.time() - start_time
                return f"Request {request_id}: {resp.status_code} ({response_time:.3f}s)"
            except Exception as e:
                return f"Request {request_id}: ERROR - {str(e)}"
        
        # Make 10 concurrent requests
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_health_request, i) for i in range(10)]
            results = [future.result() for future in as_completed(futures)]
        
        for result in results:
            logger.info(result)
            if "ERROR" in result:
                raise TestFailedException(f"Concurrent request failed: {result}")
            
    def test_6_timeout_behavior(self):
        """Test 6: Timeout behavior with different timeouts"""
        logger.info("🧪 Test 6: Timeout behavior")
        
        timeouts = [1, 5, 10, 30]
        
        for timeout in timeouts:
            try:
                start_time = time.time()
                resp = requests.get(self.auth_endpoints["health"], timeout=timeout)
                response_time = time.time() - start_time
                
                logger.info(f"✓ Timeout {timeout}s: Success ({response_time:.3f}s)")
                if response_time >= timeout:
                    raise TestFailedException(f"Response time {response_time:.3f}s >= timeout {timeout}s")
                
            except requests.exceptions.Timeout:
                logger.error(f"✗ Timeout {timeout}s: Request timed out")
                raise TestFailedException(f"Request timed out with {timeout}s timeout")
            except Exception as e:
                logger.error(f"✗ Timeout {timeout}s: {str(e)}")
                raise TestFailedException(f"Request failed with {timeout}s timeout: {e}")
                
    def test_7_reflex_state_simulation(self):
        """Test 7: Simulate Reflex state environment"""
        logger.info("🧪 Test 7: Reflex state simulation")
        
        # Test the exact request pattern used by the Reflex state
        test_user = {
            "email": "test@test.com",
            "password": "testtest",
            "role": "user"
        }
        
        # Test registration exactly like in the state
        try:
            logger.info("Making registration request exactly like Reflex state...")
            resp = requests.post(
                "http://localhost:8000/api/v1/auth/users/", 
                json=test_user, 
                timeout=15
            )
            logger.info(f"Registration response: {resp.status_code}")
            
            if resp.status_code not in [201, 400]:  # 400 if user already exists
                raise TestFailedException(f"Registration failed: {resp.status_code} - {resp.text}")
                
        except TestFailedException:
            raise
        except Exception as e:
            logger.error(f"Registration simulation failed: {str(e)}")
            raise TestFailedException(f"Registration simulation failed: {e}")
            
        # Test login exactly like in the state
        try:
            logger.info("Making login request exactly like Reflex state...")
            login_data = {"username": "test@test.com", "password": "testtest"}
            resp = requests.post(
                "http://localhost:8000/api/v1/auth/token",
                data=login_data,
                timeout=15
            )
            logger.info(f"Login response: {resp.status_code}")
            
            if resp.status_code != 200:
                raise TestFailedException(f"Login failed: {resp.status_code} - {resp.text}")
                
        except TestFailedException:
            raise
        except Exception as e:
            logger.error(f"Login simulation failed: {str(e)}")
            raise TestFailedException(f"Login simulation failed: {e}")
            
    def test_8_process_investigation(self):
        """Test 8: Investigate what's running"""
        logger.info("🧪 Test 8: Process investigation")
        
        import psutil
        
        # Find processes on port 8000
        for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'connections']):
            try:
                connections = proc.info['connections']
                if connections:
                    for conn in connections:
                        if hasattr(conn, 'laddr') and conn.laddr.port == 8000:
                            logger.info(f"Port 8000 process: PID {proc.info['pid']}, "
                                      f"Name: {proc.info['name']}, "
                                      f"Cmd: {proc.info['cmdline']}")
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
                
    def test_9_direct_socket_test(self):
        """Test 9: Direct socket connection test"""
        logger.info("🧪 Test 9: Direct socket test")
        
        import socket
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex(('localhost', 8000))
            sock.close()
            
            if result == 0:
                logger.info("✓ Socket connection to localhost:8000 successful")
            else:
                logger.error(f"✗ Socket connection failed: {result}")
                raise TestFailedException(f"Socket connection failed: {result}")
                
        except TestFailedException:
            raise
        except Exception as e:
            logger.error(f"✗ Socket test failed: {str(e)}")
            raise TestFailedException(f"Socket test failed: {e}")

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
        except TestFailedException as e:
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