#!/usr/bin/env python3
"""Login test for surveychat with visual feedback"""
from playwright.sync_api import sync_playwright
import time

print("Starting Surveychat Login Test...")
print("This test will attempt to login and show what happens")
print("Starting in 3 seconds...")
time.sleep(3)

with sync_playwright() as p:
    # Launch browser with visible UI
    browser = p.chromium.launch(
        headless=False,
        args=['--no-sandbox', '--disable-dev-shm-usage']
    )
    
    # Create context with viewport
    context = browser.new_context(
        viewport={'width': 1280, 'height': 720}
    )
    page = context.new_page()
    
    print("\n1. Opening Surveychat...")
    page.goto("http://host.docker.internal:3000", wait_until="networkidle")
    print("   ✓ Page loaded")
    time.sleep(2)
    
    print("\n2. Looking for login button...")
    login_btn = page.locator("button:has-text('Login')").first
    if login_btn.count() > 0:
        print("   ✓ Found login button, clicking...")
        login_btn.click()
        time.sleep(2)
    
    print("\n3. Filling login form...")
    
    # Fill email
    email_field = page.locator("input[type='email']").or_(page.locator("input[placeholder*='email' i]")).first
    if email_field.count() > 0:
        print("   - Entering email: test@example.com")
        email_field.fill("test@example.com")
        time.sleep(1)
    
    # Fill password
    password_field = page.locator("input[type='password']").first
    if password_field.count() > 0:
        print("   - Entering password: testpassword123")
        password_field.fill("testpassword123")
        time.sleep(1)
    
    print("\n4. Attempting to submit login...")
    
    # Look for submit button
    submit_buttons = [
        page.locator("button:has-text('Login')").last,
        page.locator("button:has-text('Sign In')"),
        page.locator("button[type='submit']"),
        page.locator("form button").last
    ]
    
    submit_clicked = False
    for btn in submit_buttons:
        if btn.count() > 0:
            print(f"   - Found submit button: '{btn.text_content()}'")
            print("   - Clicking submit...")
            btn.click()
            submit_clicked = True
            break
    
    if not submit_clicked:
        print("   ! Could not find submit button")
        print("   - Trying to submit with Enter key...")
        password_field.press("Enter")
    
    print("\n5. Waiting for response...")
    time.sleep(3)
    
    # Check for error messages
    print("\n6. Checking for error messages...")
    error_messages = page.locator("text=/error|invalid|incorrect|failed/i").all()
    if error_messages:
        print("   ! Found error messages:")
        for msg in error_messages:
            print(f"     - {msg.text_content()}")
    else:
        print("   - No visible error messages")
    
    # Check if we're still on login page
    current_url = page.url
    print(f"\n7. Current URL: {current_url}")
    
    # Check for any new elements that appeared
    print("\n8. Checking page state...")
    
    # Take screenshot
    page.screenshot(path="login_result.png")
    print("   - Screenshot saved: login_result.png")
    
    # Try to create a new user instead
    print("\n9. Looking for signup/register option...")
    signup_links = [
        page.locator("text=/sign.*up/i"),
        page.locator("text=/register/i"),
        page.locator("text=/create.*account/i")
    ]
    
    for link in signup_links:
        if link.count() > 0:
            print(f"   ✓ Found signup option: '{link.text_content()}'")
            print("   - Clicking to go to signup...")
            link.first.click()
            time.sleep(2)
            break
    
    # Check network activity
    print("\n10. Monitoring network requests...")
    print("    (Login attempts should make API calls)")
    
    # Add visual indicator for API calls
    page.evaluate("""
        // Show a message about what's happening
        const banner = document.createElement('div');
        banner.innerHTML = `
            <div style="position: fixed; top: 10px; right: 10px; background: #333; color: white; padding: 20px; border-radius: 10px; z-index: 10000; font-family: monospace;">
                <h3>Test Status</h3>
                <p>Login attempt completed</p>
                <p>If login failed, try:</p>
                <ul>
                    <li>Creating a new account first</li>
                    <li>Check if API is running</li>
                    <li>Check browser console for errors</li>
                </ul>
            </div>
        `;
        document.body.appendChild(banner);
    """)
    
    print("\n" + "="*50)
    print("TEST COMPLETE")
    print("="*50)
    print("\nThe browser will stay open for manual testing")
    print("You can:")
    print("- Try creating a new account")
    print("- Check the browser console (F12) for errors")
    print("- Inspect network requests")
    print("\nPress Ctrl+C to close")
    
    # Keep browser open
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nClosing browser...")
    
    browser.close()
    print("Done!") 