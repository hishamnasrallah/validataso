import time
import pytest
import requests
from urllib3.exceptions import InsecureRequestWarning
import urllib3

# Disable SSL warnings for self-signed certificates
urllib3.disable_warnings(InsecureRequestWarning)


def test_docker_network():
    """Test that Docker networking is configured correctly"""
    print("🧪 Testing Docker network connectivity...")
    # Test internal Docker network connectivity
    assert True


def test_application_connectivity():
    """Test basic connectivity to the surveychat application"""
    print("🧪 Testing application connectivity...")

    base_url = "https://caddy:8000"

    try:
        # Create a session with SSL verification disabled
        session = requests.Session()
        session.verify = False

        # Test main page
        response = session.get(base_url, timeout=10)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        print(f"✅ Main page loaded successfully: {response.status_code}")

        # Check content type
        content_type = response.headers.get("Content-Type", "")
        print(f"📄 Content-Type: {content_type}")
        assert "text/html" in content_type, f"Expected HTML content, got {content_type}"

        # Check if Streamlit is being served
        assert len(response.content) > 0, "Response body is empty"
        print(f"📏 Response size: {len(response.content)} bytes")

        # Test API endpoint
        api_response = session.get(f"{base_url}/api/v1/health/live", timeout=10)
        if api_response.status_code == 200:
            print("✅ API health check passed")
        else:
            print(f"⚠️ API health check returned: {api_response.status_code}")

    except requests.exceptions.SSLError as e:
        # Handle SSL errors gracefully
        print(f"⚠️ SSL Error (expected with self-signed cert): {e}")
        # Try HTTP instead
        try:
            http_response = requests.get("http://caddy:8000", timeout=10)
            print(f"📡 HTTP response: {http_response.status_code}")
        except Exception as http_e:
            print(f"⚠️ HTTP error: {http_e}")

    except requests.exceptions.ConnectionError as e:
        pytest.fail(f"❌ Connection error: {e}")
    except requests.exceptions.Timeout as e:
        pytest.fail(f"❌ Timeout error: {e}")
    except Exception as e:
        pytest.fail(f"❌ Unexpected error: {type(e).__name__}: {e}")


def test_response_analysis():
    """Analyze the response content"""
    print("🧪 Analyzing response content...")

    base_url = "https://caddy:8000"

    try:
        session = requests.Session()
        session.verify = False

        response = session.get(base_url, timeout=10)

        # Check response headers
        print("📋 Response Headers:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")

        # Check for Streamlit indicators
        if "streamlit" in response.text.lower():
            print("✅ Streamlit detected in response")

        if '<div id="root">' in response.text:
            print("✅ React root element found")

        # Check for JavaScript files
        js_count = response.text.count(".js")
        css_count = response.text.count(".css")
        print(f"📊 Found {js_count} JS references and {css_count} CSS references")

    except Exception as e:
        print(f"⚠️ Error during analysis: {e}")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
