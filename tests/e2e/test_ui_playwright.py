import pytest
from playwright.async_api import Page, expect
import asyncio

BASE_URL = "https://localhost:8000"

@pytest.mark.playwright
async def test_homepage_loads(page: Page):
    """Test that homepage loads correctly"""
    await page.goto(BASE_URL, wait_until="networkidle")
    await expect(page).to_have_title("surveychat - Reflex")
    await expect(page.locator("h1")).to_contain_text("Welcome to surveychat")

@pytest.mark.playwright
async def test_login_form_validation(page: Page):
    """Test login form validation and error handling"""
    await page.goto(BASE_URL)
    
    # Test empty form submission
    await page.click("button[type='submit']")
    
    # Test invalid email format
    await page.fill("input[type='email']", "invalid-email")
    await page.fill("input[type='password']", "password123")
    await page.click("button[type='submit']")
    
    # Test valid credentials
    await page.fill("input[type='email']", "test@example.com")
    await page.fill("input[type='password']", "validpassword")
    await page.click("button[type='submit']")

@pytest.mark.playwright
async def test_survey_creation_ui_flow(page: Page):
    """Test complete survey creation through UI"""
    await page.goto(BASE_URL)
    
    # Login first
    await page.fill("input[type='email']", "admin@example.com")
    await page.fill("input[type='password']", "adminpass")
    await page.click("button[type='submit']")
    
    # Navigate to survey creation
    await page.click("text=Create Survey")
    await expect(page).to_have_url(f"{BASE_URL}/create-survey")
    
    # Fill survey details
    await page.fill("input[name='title']", "UI Test Survey")
    await page.fill("textarea[name='description']", "Survey created through UI testing")
    
    # Add questions
    await page.click("button:has-text('Add Question')")
    await page.fill("input[name='question-text-0']", "What is your favorite color?")
    await page.select_option("select[name='question-type-0']", "multiple_choice")
    
    # Add options for multiple choice
    await page.click("button:has-text('Add Option')")
    await page.fill("input[name='option-0-0']", "Red")
    await page.click("button:has-text('Add Option')")
    await page.fill("input[name='option-0-1']", "Blue")
    await page.click("button:has-text('Add Option')")
    await page.fill("input[name='option-0-2']", "Green")
    
    # Add second question
    await page.click("button:has-text('Add Question')")
    await page.fill("input[name='question-text-1']", "Any additional comments?")
    await page.select_option("select[name='question-type-1']", "text")
    
    # Save survey
    await page.click("button:has-text('Save Survey')")
    await expect(page.locator(".success-message")).to_be_visible()

@pytest.mark.playwright
async def test_survey_preview_and_publish(page: Page):
    """Test survey preview and publishing workflow"""
    await page.goto(BASE_URL)
    
    # Login and navigate to surveys
    await page.fill("input[type='email']", "admin@example.com")
    await page.fill("input[type='password']", "adminpass")
    await page.click("button[type='submit']")
    
    await page.click("text=My Surveys")
    
    # Click on first survey
    await page.click(".survey-card:first-child")
    
    # Preview survey
    await page.click("button:has-text('Preview')")
    await expect(page.locator(".survey-preview")).to_be_visible()
    
    # Check preview content
    await expect(page.locator(".question")).to_have_count(2)
    
    # Close preview and publish
    await page.click("button:has-text('Close Preview')")
    await page.click("button:has-text('Publish')")
    
    # Confirm publish
    await page.click("button:has-text('Confirm')")
    await expect(page.locator(".status-published")).to_be_visible()

@pytest.mark.playwright
async def test_survey_response_submission(page: Page):
    """Test submitting responses to a published survey"""
    await page.goto(f"{BASE_URL}/survey/public-survey-id")
    
    # Fill out survey form
    await page.check("input[value='Blue']")  # Multiple choice question
    await page.fill("textarea[name='comments']", "Great survey, very user-friendly!")
    
    # Submit response
    await page.click("button:has-text('Submit Response')")
    
    # Verify success
    await expect(page.locator(".thank-you-message")).to_be_visible()
    await expect(page.locator("text=Thank you for your response")).to_be_visible()

@pytest.mark.playwright
async def test_survey_analytics_dashboard(page: Page):
    """Test survey analytics and reporting interface"""
    await page.goto(BASE_URL)
    
    # Login as admin
    await page.fill("input[type='email']", "admin@example.com")
    await page.fill("input[type='password']", "adminpass")
    await page.click("button[type='submit']")
    
    # Navigate to analytics
    await page.click("text=Analytics")
    
    # Check dashboard elements
    await expect(page.locator(".analytics-dashboard")).to_be_visible()
    await expect(page.locator(".total-surveys")).to_be_visible()
    await expect(page.locator(".total-responses")).to_be_visible()
    await expect(page.locator(".response-rate")).to_be_visible()
    
    # Test chart interactions
    await page.hover(".chart-container")
    await expect(page.locator(".chart-tooltip")).to_be_visible()
    
    # Test date range filter
    await page.click("input[name='date-from']")
    await page.fill("input[name='date-from']", "2024-01-01")
    await page.click("input[name='date-to']")
    await page.fill("input[name='date-to']", "2024-12-31")
    await page.click("button:has-text('Apply Filter')")

@pytest.mark.playwright
async def test_responsive_design(page: Page):
    """Test responsive design across different screen sizes"""
    # Test mobile view
    await page.set_viewport_size({"width": 375, "height": 667})
    await page.goto(BASE_URL)
    
    # Check mobile navigation
    await expect(page.locator(".mobile-menu-button")).to_be_visible()
    await page.click(".mobile-menu-button")
    await expect(page.locator(".mobile-menu")).to_be_visible()
    
    # Test tablet view
    await page.set_viewport_size({"width": 768, "height": 1024})
    await page.reload()
    await expect(page.locator(".tablet-layout")).to_be_visible()
    
    # Test desktop view
    await page.set_viewport_size({"width": 1920, "height": 1080})
    await page.reload()
    await expect(page.locator(".desktop-layout")).to_be_visible()

@pytest.mark.playwright
async def test_accessibility_features(page: Page):
    """Test accessibility features and ARIA compliance"""
    await page.goto(BASE_URL)
    
    # Test keyboard navigation
    await page.keyboard.press("Tab")
    await expect(page.locator(":focus")).to_be_visible()
    
    # Test ARIA labels
    await expect(page.locator("input[type='email']")).to_have_attribute("aria-label")
    await expect(page.locator("input[type='password']")).to_have_attribute("aria-label")
    
    # Test screen reader compatibility
    await expect(page.locator("h1")).to_have_attribute("role", "heading")
    
    # Test color contrast (basic check)
    email_input = page.locator("input[type='email']")
    await expect(email_input).to_be_visible()

@pytest.mark.playwright
async def test_error_handling_and_recovery(page: Page):
    """Test error handling and user recovery flows"""
    await page.goto(BASE_URL)
    
    # Test network error simulation
    await page.route("**/api/v1/auth/token", lambda route: route.abort())
    
    await page.fill("input[type='email']", "test@example.com")
    await page.fill("input[type='password']", "password")
    await page.click("button[type='submit']")
    
    # Check error message display
    await expect(page.locator(".error-message")).to_be_visible()
    await expect(page.locator("text=Connection error")).to_be_visible()
    
    # Test retry functionality
    await page.unroute("**/api/v1/auth/token")
    await page.click("button:has-text('Retry')")

@pytest.mark.playwright
async def test_real_time_features(page: Page):
    """Test real-time features like live response updates"""
    # Open two browser contexts to simulate multiple users
    context1 = await page.context.new_page()
    context2 = await page.context.new_page()
    
    # Admin view - watching responses
    await context1.goto(BASE_URL)
    await context1.fill("input[type='email']", "admin@example.com")
    await context1.fill("input[type='password']", "adminpass")
    await context1.click("button[type='submit']")
    await context1.click("text=Live Responses")
    
    # User view - submitting response
    await context2.goto(f"{BASE_URL}/survey/live-survey")
    await context2.fill("input[name='response']", "Real-time test response")
    await context2.click("button:has-text('Submit')")
    
    # Check if admin sees the new response
    await expect(context1.locator(".new-response")).to_be_visible(timeout=5000)
    
    await context1.close()
    await context2.close()

@pytest.mark.playwright
async def test_data_export_download(page: Page):
    """Test data export and file download functionality"""
    await page.goto(BASE_URL)
    
    # Login as admin
    await page.fill("input[type='email']", "admin@example.com")
    await page.fill("input[type='password']", "adminpass")
    await page.click("button[type='submit']")
    
    # Navigate to survey with responses
    await page.click("text=My Surveys")
    await page.click(".survey-card:first-child")
    
    # Start download
    async with page.expect_download() as download_info:
        await page.click("button:has-text('Export CSV')")
    
    download = await download_info.value
    assert download.suggested_filename.endswith('.csv')
    
    # Test JSON export
    async with page.expect_download() as download_info:
        await page.click("button:has-text('Export JSON')")
    
    download = await download_info.value
    assert download.suggested_filename.endswith('.json')

@pytest.mark.playwright
async def test_search_and_filter_ui(page: Page):
    """Test search and filtering interface"""
    await page.goto(BASE_URL)
    
    # Navigate to public surveys
    await page.click("text=Browse Surveys")
    
    # Test search functionality
    await page.fill("input[placeholder='Search surveys...']", "customer")
    await page.keyboard.press("Enter")
    
    # Verify search results
    await expect(page.locator(".survey-results")).to_be_visible()
    await expect(page.locator(".search-term")).to_contain_text("customer")
    
    # Test category filter
    await page.click("select[name='category']")
    await page.select_option("select[name='category']", "feedback")
    
    # Test date range filter
    await page.click("button:has-text('Advanced Filters')")
    await page.fill("input[name='created-after']", "2024-01-01")
    await page.click("button:has-text('Apply Filters')")
    
    # Clear filters
    await page.click("button:has-text('Clear All')")
    await expect(page.locator(".active-filters")).not_to_be_visible()

@pytest.mark.playwright
async def test_performance_and_loading(page: Page):
    """Test page performance and loading states"""
    # Monitor network requests
    requests = []
    page.on("request", lambda request: requests.append(request))
    
    # Navigate to page and measure load time
    start_time = asyncio.get_event_loop().time()
    await page.goto(BASE_URL, wait_until="networkidle")
    load_time = asyncio.get_event_loop().time() - start_time
    
    # Assert reasonable load time (under 3 seconds)
    assert load_time < 3.0, f"Page load time {load_time}s exceeds 3s threshold"
    
    # Check for loading indicators
    await page.click("text=My Surveys")
    await expect(page.locator(".loading-spinner")).to_be_visible()
    await expect(page.locator(".loading-spinner")).not_to_be_visible(timeout=10000)
    
    # Verify no excessive API calls
    api_requests = [req for req in requests if "/api/" in req.url]
    assert len(api_requests) < 20, f"Too many API requests: {len(api_requests)}" 