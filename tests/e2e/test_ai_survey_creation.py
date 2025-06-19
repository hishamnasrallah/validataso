import pytest
import json
import asyncio
from playwright.async_api import Page, expect, WebSocket
from typing import Dict, List, Any

BASE_URL = "https://localhost:8000"

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_ai_survey_creation_complete_flow(page: Page):
    """Test complete AI survey creation flow from prompt to generated questions"""
    await page.goto(BASE_URL, wait_until="networkidle")
    
    # Create new user account for demo
    await page.click("text=Sign Up")
    await page.fill("input[name='email']", "demo@surveychat.ai")
    await page.fill("input[name='password']", "DemoPass123!")
    await page.fill("input[name='confirmPassword']", "DemoPass123!")
    await page.click("button[type='submit']")
    
    # Wait for redirect to dashboard
    await expect(page).to_have_url(f"{BASE_URL}/dashboard", timeout=10000)
    await expect(page.locator("text=Welcome to SurveyChat")).to_be_visible()
    
    # Navigate to AI survey creation
    await page.click("button:has-text('Create Survey')")
    await expect(page).to_have_url(f"{BASE_URL}/surveys/create")
    
    # Enter survey prompt
    survey_prompt = "Create a customer satisfaction survey for a coffee shop focusing on service quality, product variety, and ambiance"
    await page.fill("textarea[name='surveyPrompt']", survey_prompt)
    
    # Initialize WebSocket listener for streaming
    ws_messages = []
    async def handle_ws_message(ws: WebSocket):
        ws.on("message", lambda msg: ws_messages.append(json.loads(msg)))
    
    page.on("websocket", handle_ws_message)
    
    # Click generate button
    await page.click("button:has-text('Generate Survey')")
    
    # Wait for loading state
    await expect(page.locator(".generating-indicator")).to_be_visible()
    await expect(page.locator("text=AI is generating your survey...")).to_be_visible()
    
    # Wait for streaming to complete
    await expect(page.locator(".survey-preview")).to_be_visible(timeout=30000)
    await expect(page.locator(".generating-indicator")).not_to_be_visible()
    
    # Verify survey structure
    await expect(page.locator(".survey-title")).to_be_visible()
    await expect(page.locator(".survey-section")).to_have_count(3)  # Service, Products, Ambiance
    await expect(page.locator(".survey-question")).to_have_count(10, {"timeout": 5000})
    
    # Test refresh functionality
    original_title = await page.locator(".survey-title").text_content()
    await page.click("button:has-text('Refresh Questions')")
    
    # Wait for new generation
    await expect(page.locator(".generating-indicator")).to_be_visible()
    await expect(page.locator(".generating-indicator")).not_to_be_visible(timeout=30000)
    
    # Verify questions changed
    new_title = await page.locator(".survey-title").text_content()
    assert original_title != new_title, "Survey should have different content after refresh"
    
    # Save survey
    await page.click("button:has-text('Save Survey')")
    await expect(page.locator(".success-notification")).to_be_visible()
    await expect(page.locator("text=Survey saved successfully")).to_be_visible()

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_websocket_streaming_tokens(page: Page):
    """Test real-time WebSocket token streaming during AI generation"""
    await page.goto(f"{BASE_URL}/surveys/create")
    
    # Set up WebSocket monitoring
    ws_messages = []
    ws_connected = False
    
    async def handle_websocket(ws: WebSocket):
        nonlocal ws_connected
        ws_connected = True
        ws.on("message", lambda msg: ws_messages.append(msg))
    
    page.on("websocket", handle_websocket)
    
    # Trigger AI generation
    await page.fill("textarea[name='surveyPrompt']", "Quick employee feedback survey")
    await page.click("button:has-text('Generate Survey')")
    
    # Wait for WebSocket connection
    await asyncio.sleep(1)
    assert ws_connected, "WebSocket should connect for streaming"
    
    # Verify streaming messages
    await asyncio.sleep(5)  # Allow time for streaming
    assert len(ws_messages) > 0, "Should receive streaming messages"
    
    # Verify message format
    for msg in ws_messages[:5]:  # Check first 5 messages
        data = json.loads(msg)
        assert "type" in data, "Message should have type"
        assert data["type"] in ["token", "section", "question", "complete", "error"]

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_json_schema_validation(page: Page):
    """Test that generated surveys conform to expected JSON schema"""
    await page.goto(f"{BASE_URL}/surveys/create")
    
    # Generate survey
    await page.fill("textarea[name='surveyPrompt']", "Product feedback survey for mobile app")
    await page.click("button:has-text('Generate Survey')")
    
    # Wait for generation
    await expect(page.locator(".survey-preview")).to_be_visible(timeout=30000)
    
    # Extract JSON data
    json_data = await page.evaluate("""
        () => window.__surveyData || document.querySelector('[data-survey-json]')?.dataset.surveyJson
    """)
    
    assert json_data, "Survey JSON data should be available"
    survey_data = json.loads(json_data) if isinstance(json_data, str) else json_data
    
    # Validate survey schema
    assert "data" in survey_data, "Response should have data envelope"
    assert "error" in survey_data, "Response should have error envelope"
    assert survey_data["error"] is None, "No error should be present"
    
    survey = survey_data["data"]
    assert "id" in survey
    assert "title" in survey
    assert "description" in survey
    assert "sections" in survey
    assert isinstance(survey["sections"], list)
    
    # Validate section schema
    for section in survey["sections"]:
        assert "id" in section
        assert "title" in section
        assert "description" in section
        assert "questions" in section
        assert isinstance(section["questions"], list)
        
        # Validate question schema
        for question in section["questions"]:
            assert "id" in question
            assert "text" in question
            assert "type" in question
            assert "required" in question
            assert question["type"] in ["text", "multiple_choice", "rating", "yes_no", "scale"]
            
            if question["type"] in ["multiple_choice", "rating"]:
                assert "options" in question
                assert isinstance(question["options"], list)
                assert len(question["options"]) > 0

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_deterministic_error_injection(page: Page):
    """Test error handling with deterministic error injection"""
    await page.goto(f"{BASE_URL}/surveys/create")
    
    # Enable error injection mode
    await page.evaluate("window.__DEBUG_ERROR_MODE = true")
    
    # Test network error
    await page.fill("textarea[name='surveyPrompt']", "ERROR:NETWORK - Test network failure")
    await page.click("button:has-text('Generate Survey')")
    
    await expect(page.locator(".error-notification")).to_be_visible()
    await expect(page.locator("text=Network error occurred")).to_be_visible()
    
    # Test validation error
    await page.fill("textarea[name='surveyPrompt']", "ERROR:VALIDATION - Test validation failure")
    await page.click("button:has-text('Generate Survey')")
    
    await expect(page.locator(".error-notification")).to_be_visible()
    await expect(page.locator("text=Invalid survey format")).to_be_visible()
    
    # Test AI provider error
    await page.fill("textarea[name='surveyPrompt']", "ERROR:AI_PROVIDER - Test AI failure")
    await page.click("button:has-text('Generate Survey')")
    
    await expect(page.locator(".error-notification")).to_be_visible()
    await expect(page.locator("text=AI service temporarily unavailable")).to_be_visible()
    
    # Verify error recovery
    await page.click("button:has-text('Try Again')")
    await page.fill("textarea[name='surveyPrompt']", "Normal survey prompt after error")
    await page.click("button:has-text('Generate Survey')")
    
    await expect(page.locator(".survey-preview")).to_be_visible(timeout=30000)
    await expect(page.locator(".error-notification")).not_to_be_visible()

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_survey_preview_and_editing(page: Page):
    """Test survey preview and inline editing capabilities"""
    await page.goto(f"{BASE_URL}/surveys/create")
    
    # Generate survey
    await page.fill("textarea[name='surveyPrompt']", "Brief NPS survey for SaaS product")
    await page.click("button:has-text('Generate Survey')")
    
    # Wait for generation
    await expect(page.locator(".survey-preview")).to_be_visible(timeout=30000)
    
    # Test inline editing
    await page.click(".survey-title")
    await expect(page.locator("input.title-editor")).to_be_visible()
    await page.fill("input.title-editor", "Updated Survey Title")
    await page.keyboard.press("Enter")
    
    # Edit question text
    first_question = page.locator(".survey-question").first
    await first_question.click()
    await expect(page.locator("textarea.question-editor")).to_be_visible()
    await page.fill("textarea.question-editor", "How likely are you to recommend our product?")
    await page.keyboard.press("Tab")
    
    # Add new question manually
    await page.click("button:has-text('Add Question')")
    await page.fill("input[name='newQuestionText']", "Any additional feedback?")
    await page.select_option("select[name='newQuestionType']", "text")
    await page.click("button:has-text('Add')")
    
    # Verify changes persist
    await expect(page.locator("text=Updated Survey Title")).to_be_visible()
    await expect(page.locator("text=How likely are you to recommend")).to_be_visible()
    await expect(page.locator("text=Any additional feedback?")).to_be_visible()

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_api_endpoint_direct_access(page: Page):
    """Test direct API endpoint access for survey generation"""
    # Get auth token first
    response = await page.request.post(f"{BASE_URL}/api/v1/auth/token", data={
        "username": "test@example.com",
        "password": "testpass123"
    })
    
    assert response.ok, "Should authenticate successfully"
    auth_data = await response.json()
    token = auth_data["access_token"]
    
    # Test survey generation endpoint
    response = await page.request.post(
        f"{BASE_URL}/api/v1/surveys",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        data={
            "description": "Customer onboarding experience survey",
            "refresh": False
        }
    )
    
    assert response.ok, "Survey generation should succeed"
    survey_response = await response.json()
    
    # Validate response structure
    assert "data" in survey_response
    assert "error" in survey_response
    assert survey_response["error"] is None
    
    survey = survey_response["data"]
    assert survey["title"]
    assert len(survey["sections"]) > 0
    assert len(survey["sections"][0]["questions"]) > 0

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_performance_metrics(page: Page):
    """Test performance metrics and loading times"""
    # Enable performance monitoring
    await page.goto(BASE_URL)
    
    # Measure survey generation time
    start_time = asyncio.get_event_loop().time()
    
    await page.goto(f"{BASE_URL}/surveys/create")
    await page.fill("textarea[name='surveyPrompt']", "Quick 5-question feedback survey")
    await page.click("button:has-text('Generate Survey')")
    
    # Wait for completion
    await expect(page.locator(".survey-preview")).to_be_visible(timeout=30000)
    
    generation_time = asyncio.get_event_loop().time() - start_time
    
    # Performance assertions
    assert generation_time < 15, f"Survey generation took {generation_time}s, should be under 15s"
    
    # Check resource usage
    metrics = await page.evaluate("""
        () => {
            const navigation = performance.getEntriesByType('navigation')[0];
            return {
                domContentLoaded: navigation.domContentLoadedEventEnd - navigation.domContentLoadedEventStart,
                loadComplete: navigation.loadEventEnd - navigation.loadEventStart,
                resourceCount: performance.getEntriesByType('resource').length
            };
        }
    """)
    
    assert metrics["domContentLoaded"] < 1000, "DOM should load within 1 second"
    assert metrics["resourceCount"] < 50, "Should not load excessive resources"

@pytest.mark.playwright
@pytest.mark.asyncio
async def test_mobile_responsive_survey_creation(page: Page):
    """Test survey creation on mobile viewport"""
    # Set mobile viewport
    await page.set_viewport_size({"width": 375, "height": 812})  # iPhone X size
    
    await page.goto(f"{BASE_URL}/surveys/create")
    
    # Test mobile UI elements
    await expect(page.locator(".mobile-friendly-prompt")).to_be_visible()
    
    # Generate survey on mobile
    await page.fill("textarea[name='surveyPrompt']", "Mobile shopping experience survey")
    await page.click("button:has-text('Generate')")
    
    # Verify mobile layout
    await expect(page.locator(".survey-preview")).to_be_visible(timeout=30000)
    await expect(page.locator(".mobile-survey-layout")).to_be_visible()
    
    # Test touch interactions
    question = page.locator(".survey-question").first
    await question.tap()
    await expect(page.locator(".question-actions-mobile")).to_be_visible()
    
    # Test swipe to delete
    await question.swipe("left", 100)
    await expect(page.locator(".delete-confirmation")).to_be_visible() 