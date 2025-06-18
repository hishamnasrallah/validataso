import pytest
from playwright.async_api import Page, expect

@pytest.mark.asyncio
async def test_surveychat_ui(page: Page):
    """Test the surveychat application UI with Playwright"""

    await page.goto("https://localhost:8000", wait_until="networkidle", timeout=30000)

    await expect(page).to_have_title("surveychat")

    # Check for main elements
    title_element = page.locator("h1")
    await expect(title_element).to_contain_text("surveychat")

    auth_form = page.locator("form")
    await expect(auth_form).to_be_visible()

    # Try to interact with the page
    email_input = page.locator("input[type='text']")
    await expect(email_input).to_be_visible()
    await email_input.fill("test@example.com")

    password_input = page.locator("input[type='password']")
    await expect(password_input).to_be_visible()
    await password_input.fill("testpass")

    login_button = page.locator("button:has-text('Login')")
    await expect(login_button).to_be_visible()
    await login_button.click()

    # Add assertions for post-login state if possible
    # For example, expect the URL to change or a welcome message to appear.
    # await expect(page).to_have_url("https://localhost:8000/surveys")
    # welcome_message = page.locator("text=Welcome, test@example.com")
    # await expect(welcome_message).to_be_visible()

    # Take a screenshot for debugging
    await page.screenshot(path="surveychat_after_login.png") 