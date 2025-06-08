#!/usr/bin/env python3

import asyncio
import sys
from playwright.async_api import async_playwright


async def test_surveychat():
    """Test the SurveyChat application with Playwright"""

    async with async_playwright() as p:
        print("🚀 Starting Playwright test...")

        # Launch browser
        browser = await p.chromium.launch(
            headless=False, args=["--ignore-certificate-errors"]
        )
        context = await browser.new_context(ignore_https_errors=True)
        page = await context.new_page()

        # Enable console logging
        page.on("console", lambda msg: print(f"Console: {msg.text}"))
        page.on("pageerror", lambda exc: print(f"Page Error: {exc}"))

        try:
            print("📡 Navigating to https://localhost:8000...")

            # Navigate to the app
            response = await page.goto(
                "https://localhost:8000", wait_until="networkidle", timeout=30000
            )
            print(f"✅ Response status: {response.status}")

            # Wait a bit for the page to load
            await page.wait_for_timeout(5000)

            # Check if the page title is correct
            title = await page.title()
            print(f"📄 Page title: {title}")

            # Take a screenshot
            await page.screenshot(path="surveychat_test.png")
            print("📸 Screenshot saved as surveychat_test.png")

            # Check for main elements
            try:
                # Look for SurveyChat title
                title_element = await page.wait_for_selector("h1", timeout=10000)
                title_text = await title_element.text_content()
                print(f"📝 Found title: {title_text}")

                # Look for authentication form
                auth_form = await page.query_selector("form")
                if auth_form:
                    print("🔐 Found authentication form")
                else:
                    print("❌ No authentication form found")

                # Check for Streamlit elements
                streamlit_elements = await page.query_selector_all("[data-testid]")
                print(f"🎛️ Found {len(streamlit_elements)} Streamlit elements")

                # Try to interact with the page
                email_input = await page.query_selector("input[type='text']")
                if email_input:
                    print("✏️ Found email input, testing interaction...")
                    await email_input.fill("test@example.com")

                    password_input = await page.query_selector("input[type='password']")
                    if password_input:
                        await password_input.fill("testpass")
                        print("🔑 Filled in test credentials")

                        # Look for login button
                        login_button = await page.query_selector(
                            "button:has-text('Login')"
                        )
                        if login_button:
                            print("🎯 Found login button, clicking...")
                            await login_button.click()
                            await page.wait_for_timeout(3000)

                            # Take another screenshot after login attempt
                            await page.screenshot(path="surveychat_after_login.png")
                            print("📸 Post-login screenshot saved")

            except Exception as e:
                print(f"⚠️ Error during element interaction: {e}")

            # Check network requests
            print("\n🌐 Network Analysis:")
            requests = []

            def handle_request(request):
                requests.append(
                    {
                        "url": request.url,
                        "method": request.method,
                        "resource_type": request.resource_type,
                    }
                )

            page.on("request", handle_request)

            # Reload to capture network requests
            await page.reload(wait_until="networkidle")
            await page.wait_for_timeout(3000)

            # Analyze requests
            print(f"📊 Captured {len(requests)} network requests:")
            for req in requests[-10:]:  # Show last 10 requests
                print(f"  {req['method']} {req['resource_type']}: {req['url']}")

            # Final screenshot
            await page.screenshot(path="surveychat_final.png")
            print("📸 Final screenshot saved")

            print("✅ Test completed successfully!")

        except Exception as e:
            print(f"❌ Test failed with error: {e}")
            await page.screenshot(path="surveychat_error.png")
            print("📸 Error screenshot saved")

        finally:
            await browser.close()


if __name__ == "__main__":
    print("🎭 SurveyChat Playwright Test")
    print("=" * 40)
    asyncio.run(test_surveychat())
