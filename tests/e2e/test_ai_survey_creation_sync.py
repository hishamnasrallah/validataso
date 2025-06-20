import pytest
import json
import time
from playwright.sync_api import Page, expect, WebSocket
from typing import Dict, List, Any

BASE_URL = "http://api:3000"

@pytest.mark.playwright
def test_frontend_basic_navigation(page: Page):
    """Test basic navigation on the frontend"""
    page.goto(BASE_URL, wait_until="networkidle")
    
    # Check title
    assert "surveychat" in page.title().lower()
    
    # Look for main UI elements
    assert page.locator("body").is_visible()
    
    # Check for any buttons or links related to surveys
    page_text = page.locator("body").text_content().lower()
    assert any(word in page_text for word in ["survey", "create", "chat", "start"])


@pytest.mark.playwright
def test_api_endpoints(page: Page):
    """Test that API endpoints are accessible"""
    # Test health endpoint
    response = page.request.get("http://api:8000/health/live")
    assert response.ok
    assert "alive" in response.text()
    
    # Test if API docs are available
    response = page.request.get("http://api:8000/docs")
    assert response.ok


@pytest.mark.playwright
def test_survey_creation_ui_elements(page: Page):
    """Test survey creation UI elements exist"""
    page.goto(BASE_URL, wait_until="networkidle")
    
    # Look for survey creation related elements
    # Since we don't know the exact UI, we'll check for common patterns
    
    # Check for any input fields
    inputs = page.locator("input, textarea").count()
    assert inputs > 0, "Should have some input fields"
    
    # Check for buttons
    buttons = page.locator("button").count()
    assert buttons > 0, "Should have some buttons"


@pytest.mark.playwright
@pytest.mark.slow
def test_page_responsiveness(page: Page):
    """Test that the page is responsive"""
    page.goto(BASE_URL, wait_until="networkidle")
    
    # Test desktop view
    page.set_viewport_size({"width": 1280, "height": 720})
    time.sleep(0.5)  # Allow time for any responsive changes
    desktop_content = page.locator("body").text_content()
    
    # Test mobile view
    page.set_viewport_size({"width": 375, "height": 667})
    time.sleep(0.5)  # Allow time for any responsive changes
    mobile_content = page.locator("body").text_content()
    
    # Content should still be present in both views
    assert len(desktop_content) > 0
    assert len(mobile_content) > 0


@pytest.mark.playwright
def test_console_errors(page: Page):
    """Test that there are no console errors on page load"""
    console_messages = []
    page.on("console", lambda msg: console_messages.append(msg))
    
    page.goto(BASE_URL, wait_until="networkidle")
    
    # Check for any error messages
    errors = [msg for msg in console_messages if msg.type == "error"]
    assert len(errors) == 0, f"Found console errors: {[error.text for error in errors]}"


@pytest.mark.playwright
def test_network_requests(page: Page):
    """Test that network requests are successful"""
    failed_requests = []
    
    def handle_request_failed(request):
        failed_requests.append(request.url)
    
    page.on("requestfailed", handle_request_failed)
    
    page.goto(BASE_URL, wait_until="networkidle")
    
    # Allow some time for any async requests
    time.sleep(2)
    
    assert len(failed_requests) == 0, f"Failed requests: {failed_requests}"


def test_ai_survey_creation_visible(page: Page):
    """Test AI survey creation with visible steps for VNC viewing"""
    
    # Navigate to homepage with delay
    print("Navigating to homepage...")
    page.goto("http://frontend:3000/")
    page.wait_for_timeout(2000)  # 2 second pause
    
    # Check page loaded
    print("Checking page title...")
    expect(page).to_have_title("Surveychat")
    page.wait_for_timeout(2000)
    
    # Look for login button
    print("Looking for login button...")
    login_button = page.get_by_role("button", name="Login")
    expect(login_button).to_be_visible()
    page.wait_for_timeout(2000)
    
    # Click login button
    print("Clicking login button...")
    login_button.click()
    page.wait_for_timeout(2000)
    
    # Check for email input
    print("Looking for email input...")
    email_input = page.get_by_placeholder("Email")
    expect(email_input).to_be_visible()
    page.wait_for_timeout(2000)
    
    # Type email slowly
    print("Typing email...")
    email_input.type("test@example.com", delay=100)  # 100ms between keystrokes
    page.wait_for_timeout(2000)
    
    # Check for password input
    print("Looking for password input...")
    password_input = page.get_by_placeholder("Password")
    expect(password_input).to_be_visible()
    page.wait_for_timeout(2000)
    
    # Type password slowly
    print("Typing password...")
    password_input.type("testpassword123", delay=100)
    page.wait_for_timeout(2000)
    
    # Highlight the login form
    print("Highlighting login form...")
    page.evaluate("""
        const form = document.querySelector('form');
        if (form) {
            form.style.border = '5px solid red';
            form.style.boxShadow = '0 0 20px red';
        }
    """)
    page.wait_for_timeout(3000)
    
    print("Test completed - form highlighted") 