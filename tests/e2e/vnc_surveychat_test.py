#!/usr/bin/env python3
"""Interactive surveychat test for VNC viewing"""
from playwright.sync_api import sync_playwright
import time

print("Starting Surveychat Interactive Test...")
print("Make sure you're connected to VNC at vnc://localhost:5900 (password: password)")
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
    
    print("\nBrowser launched!")
    
    # Navigate to surveychat
    print("Opening Surveychat...")
    page.goto("http://host.docker.internal:3000", wait_until="networkidle")
    print("✓ Surveychat loaded")
    time.sleep(2)
    
    # Take screenshot
    page.screenshot(path="surveychat_home.png")
    print("Screenshot saved: surveychat_home.png")
    
    # Check what's on the page
    print("\nAnalyzing page elements...")
    
    # Count elements
    buttons = page.locator("button").all()
    inputs = page.locator("input").all()
    
    print(f"Found {len(buttons)} buttons:")
    for i, btn in enumerate(buttons):
        try:
            text = btn.text_content()
            print(f"  Button {i+1}: {text}")
        except:
            pass
    
    print(f"\nFound {len(inputs)} input fields:")
    for i, inp in enumerate(inputs):
        try:
            placeholder = inp.get_attribute("placeholder") or inp.get_attribute("name") or "unnamed"
            print(f"  Input {i+1}: {placeholder}")
        except:
            pass
    
    # Try to find and click login button
    print("\nLooking for login button...")
    login_btn = page.locator("button:has-text('Login')").first
    if login_btn.count() > 0:
        print("✓ Found login button, clicking...")
        login_btn.click()
        time.sleep(2)
        
        # Try to fill login form
        print("\nTrying to fill login form...")
        
        # Look for email/username field
        email_field = page.locator("input[type='email']").or_(page.locator("input[name='email']")).or_(page.locator("input[placeholder*='email' i]")).first
        if email_field.count() > 0:
            print("Found email field, filling...")
            email_field.fill("test@example.com")
            time.sleep(1)
        
        # Look for password field
        password_field = page.locator("input[type='password']").first
        if password_field.count() > 0:
            print("Found password field, filling...")
            password_field.fill("testpassword123")
            time.sleep(1)
        
        # Take screenshot of filled form
        page.screenshot(path="surveychat_login_filled.png")
        print("Screenshot saved: surveychat_login_filled.png")
    
    # Check for signup option
    print("\nLooking for signup option...")
    signup = page.locator("text=/sign.*up/i").first
    if signup.count() > 0:
        print("✓ Found signup option")
        print("You might need to create an account first")
    
    # Highlight all interactive elements
    print("\nHighlighting interactive elements...")
    page.evaluate("""
        // Highlight buttons in red
        document.querySelectorAll('button').forEach(btn => {
            btn.style.border = '3px solid red';
            btn.style.boxShadow = '0 0 15px red';
        });
        
        // Highlight inputs in green
        document.querySelectorAll('input, textarea').forEach(input => {
            input.style.border = '3px solid green';
            input.style.boxShadow = '0 0 10px green';
        });
        
        // Highlight links in blue
        document.querySelectorAll('a').forEach(link => {
            link.style.border = '2px solid blue';
            link.style.padding = '2px';
        });
    """)
    
    print("\nTest setup complete!")
    print("=" * 50)
    print("You can now interact with the app manually")
    print("The browser will stay open for 5 minutes")
    print("Press Ctrl+C to stop")
    print("=" * 50)
    
    # Keep browser open for manual interaction
    try:
        start_time = time.time()
        while True:
            elapsed = int(time.time() - start_time)
            remaining = 300 - elapsed
            if remaining <= 0:
                break
            print(f"Time remaining: {remaining} seconds...", end='\r')
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nStopped by user")
    
    # Final screenshot
    page.screenshot(path="surveychat_final.png")
    print("\nFinal screenshot saved: surveychat_final.png")
    
    browser.close()
    print("Test complete!") 