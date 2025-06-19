import pytest
from playwright.sync_api import Page, expect


@pytest.mark.playwright
def test_api_health_check(page: Page):
    """Simple test to verify API is accessible"""
    # API endpoint on port 8000
    api_url = "http://api:8000"
    
    # Navigate to health endpoint
    page.goto(f"{api_url}/health/live", wait_until="domcontentloaded")
    
    # Check response
    content = page.content()
    assert "alive" in content or "ok" in content.lower()


@pytest.mark.playwright
def test_frontend_loads(page: Page):
    """Test that frontend loads successfully"""
    # Frontend is on port 3000
    frontend_url = "http://api:3000"
    
    # Navigate to home page
    page.goto(frontend_url, wait_until="networkidle")
    
    # Wait for page to load
    page.wait_for_load_state("networkidle")
    
    # Check that we have some content
    assert page.title() is not None
    assert "surveychat" in page.title().lower()
    
    # Look for common elements that should be present
    body_text = page.locator("body").text_content()
    assert len(body_text) > 0


@pytest.mark.playwright 
def test_survey_page_accessible(page: Page):
    """Test that main page has survey-related content"""
    frontend_url = "http://api:3000"
    
    # Navigate to home page
    page.goto(frontend_url, wait_until="domcontentloaded")
    
    # Check title
    assert "surveychat" in page.title().lower()
    
    # Check for survey-related content on the main page
    page_text = page.locator("body").text_content().lower()
    assert "survey" in page_text or "create" in page_text or "chat" in page_text 