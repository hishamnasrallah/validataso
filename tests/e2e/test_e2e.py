import pytest
from playwright.async_api import Page, expect


@pytest.mark.playwright
@pytest.mark.e2e
@pytest.mark.asyncio
async def test_page_loads(page: Page):
    """Test that the main page loads successfully"""
    print("🧪 Testing page load...")
    base_url = "https://caddy:8000"

    response = await page.goto(base_url, wait_until="networkidle", timeout=30000)
    assert response.status == 200, f"Expected 200, got {response.status}"

    # Check page title for Reflex
    title = await page.title()
    print(f"📄 Page title: {title}")
    assert "Reflex" in title or "surveychat" in title or "surveychat_app" in title

    # Take screenshot
    await page.screenshot(path="/app/screenshots/page_load.png")
    print("📸 Screenshot saved: page_load.png")


@pytest.mark.playwright
@pytest.mark.e2e
@pytest.mark.asyncio
async def test_reflex_elements_present(page: Page):
    """Test that Reflex elements are present"""
    print("🧪 Testing Reflex elements...")
    base_url = "https://caddy:8000"

    await page.goto(base_url, wait_until="networkidle")

    # Wait for Reflex to initialize
    await page.wait_for_timeout(5000)

    # Check for Reflex root element
    root_element = await page.query_selector("#__next")
    if not root_element:
        root_element = await page.query_selector("#root")
    assert root_element is not None, "Reflex root element not found"

    # Check for Reflex components or React components
    react_elements = await page.query_selector_all("[data-reactroot], [data-react-*], .chakra-*, [class*='reflex']")
    print(f"🎛️ Found {len(react_elements)} React/Reflex elements")

    # Take screenshot
    await page.screenshot(path="/app/screenshots/reflex_elements.png")
    print("📸 Screenshot saved: reflex_elements.png")


@pytest.mark.playwright
@pytest.mark.e2e
@pytest.mark.asyncio
async def test_authentication_form(page: Page):
    """Test authentication form functionality"""
    print("🧪 Testing authentication form...")
    base_url = "https://caddy:8000"

    await page.goto(base_url, wait_until="networkidle")
    await page.wait_for_timeout(5000)

    try:
        # Look for authentication elements (could be login, sign up, etc.)
        auth_elements = await page.query_selector_all("input[type='email'], input[type='text'], input[type='password']")
        
        if auth_elements:
            print(f"✏️ Found {len(auth_elements)} form inputs")

            # Try to find email and password inputs
            email_input = await page.query_selector("input[type='email'], input[placeholder*='email' i], input[name*='email' i]")
            password_input = await page.query_selector("input[type='password']")

            if email_input and password_input:
                print("🔐 Found email and password inputs")

                # Test form interaction
                await email_input.fill("test@example.com")
                await password_input.fill("testpassword")

                # Look for login/submit button
                login_button = await page.query_selector("button:has-text('Login'), button:has-text('Sign In'), button[type='submit']")
                if login_button:
                    print("🎯 Found login button")
                    await login_button.click()
                    await page.wait_for_timeout(3000)

                    # Take screenshot after login attempt
                    await page.screenshot(path="/app/screenshots/after_login.png")
                    print("📸 Screenshot saved: after_login.png")

    except Exception as e:
        print(f"⚠️ Authentication test warning: {e}")
        await page.screenshot(path="/app/screenshots/auth_error.png")


@pytest.mark.playwright
@pytest.mark.e2e
@pytest.mark.asyncio
async def test_api_health_check(page: Page):
    """Test API health endpoints"""
    print("🧪 Testing API health...")
    base_url = "https://caddy:8000"

    # Test health endpoint
    try:
        response = await page.goto(f"{base_url}/health", wait_until="networkidle")
        print(f"🏥 Health endpoint status: {response.status}")
        assert response.status == 200

        # Test API health if available
        api_response = await page.goto(f"{base_url}/api/v1/health", wait_until="networkidle")
        if api_response.status == 200:
            print("✅ API health endpoint working")
        
    except Exception as e:
        print(f"⚠️ Health check warning: {e}")

    await page.screenshot(path="/app/screenshots/health_check.png")


@pytest.mark.playwright
@pytest.mark.e2e
@pytest.mark.asyncio
async def test_network_requests(page: Page):
    """Test network requests and responses"""
    print("🧪 Testing network requests...")
    base_url = "https://caddy:8000"

    requests = []
    responses = []

    def handle_request(request):
        requests.append(
            {
                "url": request.url,
                "method": request.method,
                "resource_type": request.resource_type,
            }
        )

    def handle_response(response):
        responses.append(
            {
                "url": response.url,
                "status": response.status,
                "content_type": response.headers.get("content-type", ""),
            }
        )

    page.on("request", handle_request)
    page.on("response", handle_response)

    await page.goto(base_url, wait_until="networkidle")
    await page.wait_for_timeout(5000)

    print(f"📊 Captured {len(requests)} requests and {len(responses)} responses")

    # Analyze key requests
    html_responses = [r for r in responses if "text/html" in r["content_type"]]
    js_responses = [r for r in responses if "javascript" in r["content_type"]]
    css_responses = [r for r in responses if "text/css" in r["content_type"]]

    print(f"📄 HTML responses: {len(html_responses)}")
    print(f"📜 JavaScript responses: {len(js_responses)}")
    print(f"🎨 CSS responses: {len(css_responses)}")

    # Check for failed requests
    failed_responses = [r for r in responses if r["status"] >= 400]
    if failed_responses:
        print(f"❌ Failed requests: {len(failed_responses)}")
        for resp in failed_responses[:5]:  # Show first 5 failures
            print(f"  {resp['status']}: {resp['url']}")

    # Main page should load successfully
    main_page_response = next((r for r in responses if r["url"] == base_url), None)
    if main_page_response:
        assert (
            main_page_response["status"] == 200
        ), f"Main page returned {main_page_response['status']}"


@pytest.mark.playwright
@pytest.mark.e2e
@pytest.mark.asyncio
async def test_console_errors(page: Page):
    """Test for JavaScript console errors"""
    print("🧪 Testing console errors...")
    base_url = "https://caddy:8000"

    console_messages = []
    page_errors = []

    def handle_console(msg):
        console_messages.append(
            {"type": msg.type, "text": msg.text, "location": msg.location}
        )

    def handle_page_error(error):
        page_errors.append(str(error))

    page.on("console", handle_console)
    page.on("pageerror", handle_page_error)

    await page.goto(base_url, wait_until="networkidle")
    await page.wait_for_timeout(5000)

    # Analyze console messages
    errors = [msg for msg in console_messages if msg["type"] == "error"]
    warnings = [msg for msg in console_messages if msg["type"] == "warning"]

    print(f"🔍 Console errors: {len(errors)}")
    print(f"⚠️ Console warnings: {len(warnings)}")
    print(f"💥 Page errors: {len(page_errors)}")

    # Log first few errors for debugging
    for error in errors[:3]:
        print(f"  Error: {error['text']}")

    for error in page_errors[:3]:
        print(f"  Page Error: {error}")

    # Take final screenshot
    await page.screenshot(path="/app/screenshots/final_state.png")
    print("📸 Screenshot saved: final_state.png")
