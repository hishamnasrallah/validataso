#!/usr/bin/env python3
"""
Test authentication within the exact Reflex state execution context
"""
import sys
import os
import time
import logging
import requests
import threading
from concurrent.futures import ThreadPoolExecutor

# Add the app to path
sys.path.insert(0, '/app')

# Set up logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_in_thread_context():
    """Test API calls in different thread contexts"""
    logger.info("🧪 Testing API calls in different contexts")
    
    def make_request(context_name, use_session=False):
        try:
            start_time = time.time()
            if use_session:
                session = requests.Session()
                resp = session.get("http://localhost:8000/health/live", timeout=5)
                session.close()
            else:
                resp = requests.get("http://localhost:8000/health/live", timeout=5)
            
            response_time = time.time() - start_time
            logger.info(f"✓ {context_name}: {resp.status_code} ({response_time:.3f}s)")
            return True
        except Exception as e:
            logger.error(f"✗ {context_name}: {str(e)}")
            return False
    
    results = {}
    
    # Test 1: Main thread
    results['main_thread'] = make_request("Main Thread")
    
    # Test 2: Main thread with session
    results['main_thread_session'] = make_request("Main Thread + Session", use_session=True)
    
    # Test 3: Background thread
    def bg_test():
        return make_request("Background Thread")
    
    with ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(bg_test)
        results['background_thread'] = future.result()
    
    # Test 4: Multiple threads
    def multi_test(thread_id):
        return make_request(f"Thread-{thread_id}")
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(multi_test, i) for i in range(5)]
        multi_results = [f.result() for f in futures]
        results['multi_thread'] = all(multi_results)
    
    logger.info(f"Context test results: {results}")
    return results

def test_exact_reflex_pattern():
    """Test the exact same pattern as Reflex state uses"""
    logger.info("🧪 Testing exact Reflex state pattern")
    
    # Import the exact same modules that the state uses
    API_URL = os.getenv("API_URL", "http://localhost:8000/api/v1")
    
    try:
        # Test registration - exact same code as state
        data = {"email": "test@test.com", "password": "testtest", "role": "user"}
        logger.info(f"Making registration request to: {API_URL}/auth/users/")
        
        for attempt in range(3):
            try:
                resp = requests.post(f"{API_URL}/auth/users/", json=data, timeout=15)
                logger.info(f"Registration response: {resp.status_code}")
                if resp.status_code in [201, 400]:  # 400 = already exists
                    break
            except requests.exceptions.RequestException as e:
                logger.warning(f"Registration attempt {attempt + 1} failed: {str(e)}")
                if attempt < 2:
                    time.sleep(2)
                else:
                    raise
        
        # Test login - exact same code as state  
        login_data = {"username": "test@test.com", "password": "testtest"}
        logger.info(f"Making request to: {API_URL}/auth/token")
        
        for attempt in range(3):
            try:
                resp = requests.post(f"{API_URL}/auth/token", data=login_data, timeout=15)
                logger.info(f"Login response: {resp.status_code}")
                if resp.status_code == 200:
                    token_data = resp.json()
                    logger.info("✓ Login successful - got tokens")
                    return True
                else:
                    logger.error(f"Login failed: {resp.status_code} - {resp.text}")
                    return False
            except requests.exceptions.RequestException as e:
                logger.warning(f"Login attempt {attempt + 1} failed: {str(e)}")
                if attempt < 2:
                    time.sleep(2)
                else:
                    raise
                    
    except Exception as e:
        logger.error(f"Reflex pattern test failed: {str(e)}")
        return False

def test_network_stack():
    """Test the network stack more thoroughly"""
    logger.info("🧪 Testing network stack")
    
    import socket
    import urllib3
    
    # Test 1: Raw socket
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('127.0.0.1', 8000))
        sock.close()
        logger.info(f"✓ Raw socket to 127.0.0.1:8000: {result == 0}")
    except Exception as e:
        logger.error(f"✗ Raw socket test failed: {e}")
    
    # Test 2: Different localhost variants
    hosts = ['localhost', '127.0.0.1', '0.0.0.0']
    for host in hosts:
        try:
            start_time = time.time()
            resp = requests.get(f"http://{host}:8000/health/live", timeout=5)
            response_time = time.time() - start_time
            logger.info(f"✓ {host}: {resp.status_code} ({response_time:.3f}s)")
        except Exception as e:
            logger.error(f"✗ {host}: {str(e)}")
    
    # Test 3: Connection pooling
    try:
        session = requests.Session()
        for i in range(5):
            start_time = time.time()
            resp = session.get("http://localhost:8000/health/live", timeout=5)
            response_time = time.time() - start_time
            logger.info(f"✓ Pooled request {i+1}: {resp.status_code} ({response_time:.3f}s)")
        session.close()
    except Exception as e:
        logger.error(f"✗ Connection pooling test failed: {e}")

def test_import_context():
    """Test if imports affect the network stack"""
    logger.info("🧪 Testing import context effects")
    
    # Test before importing Reflex modules
    try:
        resp = requests.get("http://localhost:8000/health/live", timeout=5)
        logger.info(f"✓ Before Reflex imports: {resp.status_code}")
    except Exception as e:
        logger.error(f"✗ Before Reflex imports: {e}")
    
    # Import Reflex modules (like in the state)
    try:
        import reflex as rx
        from surveychat_app.state import AppState
        logger.info("✓ Imported Reflex modules")
        
        # Test after importing
        resp = requests.get("http://localhost:8000/health/live", timeout=5)
        logger.info(f"✓ After Reflex imports: {resp.status_code}")
        
        # Test creating state instance
        state = AppState()
        resp = requests.get("http://localhost:8000/health/live", timeout=5)
        logger.info(f"✓ After creating AppState: {resp.status_code}")
        
    except Exception as e:
        logger.error(f"✗ Import context test failed: {e}")

def main():
    logger.info("🚀 Starting Reflex context debugging")
    
    # Run all tests
    test_in_thread_context()
    test_exact_reflex_pattern()
    test_network_stack()
    test_import_context()
    
    logger.info("🏁 Reflex context debugging complete")

if __name__ == "__main__":
    main() 