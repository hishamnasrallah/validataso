#!/usr/bin/env python3
import requests
import json
import sys
import os
import logging
from urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

__test__ = False

def check_endpoint(url, name, method="GET", data=None, headers=None):
    logger.info(f"Testing {name}: {method} {url}")
    try:
        if method == "GET":
            response = requests.get(url, verify=False, timeout=5, headers=headers)
        elif method == "POST":
            response = requests.post(url, json=data, verify=False, timeout=5, headers=headers)
        logger.info(f"  Status: {response.status_code}")
        logger.debug(f"  Headers: {dict(response.headers)}")
        if response.status_code < 400:
            logger.info(f"  ✓ {name} is accessible")
            try:
                logger.debug(f"  Response: {response.json() if response.content else 'Empty'}")
            except:
                logger.debug(f"  Response: {response.text[:200] if response.text else 'Empty'}")
        else:
            logger.error(f"  ✗ {name} returned error: {response.status_code}")
            logger.error(f"  Response: {response.text}")
        return response.status_code < 400
    except requests.exceptions.ConnectionError as e:
        logger.error(f"  ✗ {name} connection failed: {e}")
        return False
    except Exception as e:
        logger.error(f"  ✗ {name} error: {type(e).__name__}: {e}")
        return False

def main():
    base_urls = [
        "https://localhost:8000",
        "http://localhost:8000",
        "http://localhost:8001",
        "http://localhost:3000"
    ]
    
    endpoints = [
        ("health", "/health", "GET"),
        ("API health", "/api/health/live", "GET"),
        ("API docs", "/docs", "GET"),
        ("OpenAPI schema", "/openapi.json", "GET"),
        ("Reflex frontend", "/", "GET"),
        ("Reflex static", "/_next/static/chunks/main.js", "GET"),
        ("Reflex event WS info", "/_event/ws", "GET"),
    ]
    
    logger.info("=" * 60)
    logger.info("Frontend-Backend Communication Test")
    logger.info("=" * 60)
    
    results = {}
    for base_url in base_urls:
        logger.info(f"\nTesting base URL: {base_url}")
        results[base_url] = {}
        for name, path, method in endpoints:
            url = f"{base_url}{path}"
            results[base_url][name] = check_endpoint(url, name, method)
    
    logger.info("\n" + "=" * 60)
    logger.info("Summary:")
    logger.info("=" * 60)
    for base_url, tests in results.items():
        working = sum(1 for v in tests.values() if v)
        total = len(tests)
        logger.info(f"{base_url}: {working}/{total} endpoints working")
    
    logger.info("\n" + "=" * 60)
    logger.info("Recommendations:")
    logger.info("=" * 60)
    
    if not any(results.get("https://localhost:8000", {}).values()):
        logger.warning("HTTPS on port 8000 (Caddy) is not accessible. Check if Caddy is running.")
    
    if results.get("http://localhost:8001", {}).get("API health"):
        logger.info("Backend API is accessible on port 8001")
    else:
        logger.warning("Backend API is not accessible on port 8001. Check if Reflex backend is running.")
    
    if results.get("http://localhost:3000", {}).get("Reflex frontend"):
        logger.info("Frontend is accessible on port 3000")
    else:
        logger.warning("Frontend is not accessible on port 3000. Check if Reflex frontend is running.")
    
    logger.info("\nChecking Reflex configuration...")
    if os.path.exists("rxconfig.py"):
        with open("rxconfig.py", "r") as f:
            content = f.read()
            if "api_url" in content:
                for line in content.split("\n"):
                    if "api_url" in line:
                        logger.info(f"  Found: {line.strip()}")

if __name__ == "__main__":
    main() 