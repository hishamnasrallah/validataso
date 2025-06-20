"""Interactive demo of surveychat app in VNC"""
import pytest
from playwright.sync_api import Page
import time

def test_surveychat_interactive_demo(page: Page):
    """Interactive demo showcasing surveychat features"""
    
    print("\n=== Starting Surveychat Demo ===")
    print("Connect to VNC at vnc://localhost:5900 (password: password)")
    print("Waiting for you to connect...\n")
    page.wait_for_timeout(5000)  # Give time to connect to VNC
    
    # Navigate to the app
    print("1. Opening Surveychat application...")
    max_retries = 5
    for i in range(max_retries):
        try:
            page.goto("http://frontend:3000/", wait_until="networkidle", timeout=30000)
            print("   ✓ Successfully loaded Surveychat!")
            break
        except Exception as e:
            if i < max_retries - 1:
                print(f"   - Retry {i+1}/{max_retries}: App still starting...")
                page.wait_for_timeout(5000)
            else:
                print(f"   ! Could not connect: {e}")
                return
    
    # Take initial screenshot
    page.screenshot(path="surveychat_home.png")
    print("   - Screenshot saved: surveychat_home.png")
    
    # Wait to show the UI
    print("\n2. Examining the home page...")
    page.wait_for_timeout(3000)
    
    # Count elements
    buttons = page.locator("button").count()
    inputs = page.locator("input").count()
    links = page.locator("a").count()
    
    print(f"   - Found {buttons} buttons")
    print(f"   - Found {inputs} input fields")
    print(f"   - Found {links} links")
    
    # Highlight interactive elements
    print("\n3. Highlighting interactive elements...")
    page.evaluate("""
        // Highlight all buttons in red
        document.querySelectorAll('button').forEach(btn => {
            btn.style.border = '3px solid red';
            btn.style.boxShadow = '0 0 10px red';
        });
        
        // Highlight all inputs in green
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
    page.wait_for_timeout(3000)
    
    # Look for specific features
    print("\n4. Looking for key features...")
    
    # Check for login
    if page.locator("button:has-text('Login')").count() > 0:
        print("   ✓ Login button found")
        login_btn = page.locator("button:has-text('Login')").first
        login_btn.hover()
        page.wait_for_timeout(1000)
        print("   - Clicking login button...")
        login_btn.click()
        page.wait_for_timeout(3000)
        page.screenshot(path="surveychat_login.png")
        print("   - Screenshot saved: surveychat_login.png")
    
    # Check for survey creation
    if page.locator("button:has-text('Create')").count() > 0 or page.locator("text=Create Survey").count() > 0:
        print("   ✓ Survey creation feature found")
        create_element = page.locator("button:has-text('Create')").or_(page.locator("text=Create Survey")).first
        create_element.hover()
        page.wait_for_timeout(1000)
    
    # Check for AI features
    if page.locator("text=/AI|artificial|generate/i").count() > 0:
        print("   ✓ AI features detected")
        page.evaluate("""
            // Highlight AI-related elements
            document.querySelectorAll('*').forEach(el => {
                if (el.textContent && el.textContent.match(/AI|artificial|generate/i)) {
                    el.style.backgroundColor = 'rgba(255, 255, 0, 0.3)';
                    el.style.border = '2px dashed purple';
                }
            });
        """)
        page.wait_for_timeout(2000)
    
    # Check for chat interface
    if page.locator("textarea").count() > 0 or page.locator("input[placeholder*='chat' i]").count() > 0:
        print("   ✓ Chat interface found")
        chat_input = page.locator("textarea").or_(page.locator("input[placeholder*='chat' i]")).first
        chat_input.hover()
        page.wait_for_timeout(1000)
        print("   - Typing in chat...")
        chat_input.fill("Help me create a customer satisfaction survey with 5 questions")
        page.wait_for_timeout(2000)
    
    # Navigate around
    print("\n5. Exploring navigation...")
    all_links = page.locator("a").all()
    if all_links:
        print(f"   - Found {len(all_links)} navigation links")
        for i, link in enumerate(all_links[:3]):  # Check first 3 links
            try:
                href = link.get_attribute("href")
                text = link.text_content()
                print(f"   - Link {i+1}: {text} -> {href}")
            except:
                pass
    
    # Final demo loop
    print("\n6. Running demo loop...")
    print("   The app will stay open for exploration")
    print("   Feel free to interact with it via VNC")
    
    # Keep alive for manual interaction
    for i in range(6):  # 60 seconds total
        print(f"   - Demo time remaining: {60-i*10} seconds...")
        page.wait_for_timeout(10000)
        
        # Periodically refresh highlights
        if i % 2 == 0:
            page.evaluate("""
                // Pulse effect on buttons
                document.querySelectorAll('button').forEach(btn => {
                    btn.style.transition = 'all 0.5s ease';
                    btn.style.transform = 'scale(1.05)';
                    setTimeout(() => {
                        btn.style.transform = 'scale(1)';
                    }, 500);
                });
            """)
    
    print("\n=== Demo Complete ===")
    print("Thank you for watching the Surveychat demo!")
    page.screenshot(path="surveychat_final.png")
    print("Final screenshot saved: surveychat_final.png") 