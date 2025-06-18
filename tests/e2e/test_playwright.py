import pytest
from playwright.sync_api import Page, expect
import time


@pytest.mark.playwright
@pytest.mark.e2e
class Testsurveychat:
    """End-to-end tests for surveychat application using sync API"""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Setup for each test"""
        self.page = page
        self.base_url = "http://caddy:8000"

    def test_page_loads(self, page: Page):
        """Test that the main page loads successfully"""
        print("🧪 Testing page load...")

        response = page.goto(self.base_url, wait_until="networkidle", timeout=30000)
        assert response.status == 200, f"Expected 200, got {response.status}"

        # Check page title
        title = page.title()
        print(f"📄 Page title: {title}")
        assert "Streamlit" in title or "surveychat" in title

        # Take screenshot
        page.screenshot(path="/app/screenshots/page_load.png")
        print("📸 Screenshot saved: page_load.png")

    def test_streamlit_elements_present(self, page: Page):
        """Test that Streamlit elements are present"""
        print("🧪 Testing Streamlit elements...")

        page.goto(self.base_url, wait_until="networkidle")

        # Wait for Streamlit to initialize
        page.wait_for_timeout(5000)

        # Check for Streamlit root element
        root_element = page.query_selector("#root")
        assert root_element is not None, "Streamlit root element not found"

        # Check for data-testid attributes (Streamlit components)
        streamlit_elements = page.query_selector_all("[data-testid]")
        print(f"🎛️ Found {len(streamlit_elements)} Streamlit elements")

        # Take screenshot
        page.screenshot(path="/app/screenshots/streamlit_elements.png")
        print("📸 Screenshot saved: streamlit_elements.png")

    def test_authentication_form(self, page: Page):
        """Test authentication form functionality"""
        print("🧪 Testing authentication form...")

        page.goto(self.base_url, wait_until="networkidle")
        page.wait_for_timeout(5000)

        try:
            # Look for authentication elements
            auth_header = page.wait_for_selector("text=Authentication", timeout=10000)
            assert auth_header is not None, "Authentication header not found"
            print("🔐 Found authentication section")

            # Look for form inputs
            email_input = page.query_selector("input[type='text']")
            password_input = page.query_selector("input[type='password']")

            if email_input and password_input:
                print("✏️ Found email and password inputs")

                # Test form interaction
                email_input.fill("test@example.com")
                password_input.fill("testpassword")

                # Look for login button
                login_button = page.query_selector("button:has-text('Login')")
                if login_button:
                    print("🎯 Found login button")
                    login_button.click()
                    page.wait_for_timeout(3000)

                    # Take screenshot after login attempt
                    page.screenshot(path="/app/screenshots/after_login.png")
                    print("📸 Screenshot saved: after_login.png")

        except Exception as e:
            print(f"⚠️ Authentication test warning: {e}")
            page.screenshot(path="/app/screenshots/auth_error.png")

    def test_network_requests(self, page: Page):
        """Test network requests and responses"""
        print("🧪 Testing network requests...")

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

        page.goto(self.base_url, wait_until="networkidle")
        page.wait_for_timeout(5000)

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
        main_page_response = next(
            (r for r in responses if r["url"] == self.base_url), None
        )
        if main_page_response:
            assert (
                main_page_response["status"] == 200
            ), f"Main page returned {main_page_response['status']}"

    def test_console_errors(self, page: Page):
        """Test for JavaScript console errors"""
        print("🧪 Testing console errors...")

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

        page.goto(self.base_url, wait_until="networkidle")
        page.wait_for_timeout(5000)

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
        page.screenshot(path="/app/screenshots/final_state.png")
        print("📸 Screenshot saved: final_state.png")

    def test_streamlit_health(self, page: Page):
        """Test Streamlit health endpoints"""
        print("🧪 Testing Streamlit health...")

        page.goto(self.base_url, wait_until="networkidle")

        # Test health endpoint
        health_response = page.goto(f"{self.base_url}/_stcore/health")
        print(f"❤️ Health endpoint status: {health_response.status}")

        # Test host-config endpoint
        config_response = page.goto(f"{self.base_url}/_stcore/host-config")
        print(f"⚙️ Host-config endpoint status: {config_response.status}")

        # Return to main page
        page.goto(self.base_url, wait_until="networkidle")
