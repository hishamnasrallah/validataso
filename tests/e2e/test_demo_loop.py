"""Demo loop to showcase surveychat functionality"""
import pytest
from playwright.sync_api import Page
import time

def test_surveychat_demo_loop(page: Page):
    """Continuous demo of surveychat app features"""
    
    # Run demo 3 times
    for iteration in range(3):
        print(f"\n=== Demo Iteration {iteration + 1} ===\n")
        
        try:
            # Navigate to the app
            print("1. Opening Surveychat application...")
            page.goto("http://frontend:3000/")
            page.wait_for_timeout(3000)
            
            # Check if we need to handle any errors
            if "error" in page.url.lower() or page.locator("text=error").count() > 0:
                print("   - Error detected, taking screenshot...")
                page.screenshot(path=f"error_{iteration}.png")
            
            # Look for login elements
            print("2. Checking for authentication elements...")
            if page.locator("button:has-text('Login')").count() > 0:
                print("   - Login button found")
                page.locator("button:has-text('Login')").click()
                page.wait_for_timeout(2000)
            
            # Check for survey creation button
            print("3. Looking for survey creation features...")
            if page.locator("button:has-text('Create')").count() > 0:
                print("   - Create survey button found")
                page.locator("button:has-text('Create')").first.click()
                page.wait_for_timeout(2000)
            
            # Look for AI features
            print("4. Checking for AI question generation...")
            if page.locator("text=AI").count() > 0:
                print("   - AI features detected")
                # Highlight AI elements
                page.evaluate("""
                    const aiElements = document.querySelectorAll('*:not(script):not(style)');
                    aiElements.forEach(el => {
                        if (el.textContent && el.textContent.includes('AI')) {
                            el.style.border = '3px solid blue';
                            el.style.backgroundColor = 'rgba(0, 0, 255, 0.1)';
                        }
                    });
                """)
                page.wait_for_timeout(2000)
            
            # Look for form inputs
            print("5. Examining form elements...")
            inputs = page.locator("input").count()
            buttons = page.locator("button").count()
            print(f"   - Found {inputs} input fields and {buttons} buttons")
            
            # Highlight interactive elements
            page.evaluate("""
                // Highlight all buttons
                document.querySelectorAll('button').forEach(btn => {
                    btn.style.boxShadow = '0 0 10px red';
                });
                
                // Highlight all inputs
                document.querySelectorAll('input').forEach(input => {
                    input.style.border = '2px solid green';
                });
            """)
            page.wait_for_timeout(3000)
            
            # Try to interact with chat if available
            print("6. Looking for chat interface...")
            if page.locator("textarea").count() > 0 or page.locator("input[placeholder*='chat']").count() > 0:
                print("   - Chat interface found")
                chat_input = page.locator("textarea").first or page.locator("input[placeholder*='chat']").first
                chat_input.fill("Create a customer satisfaction survey")
                page.wait_for_timeout(2000)
            
            # Take a screenshot
            print("7. Capturing current state...")
            page.screenshot(path=f"demo_iteration_{iteration + 1}.png")
            
            # Navigate through any available pages
            print("8. Exploring navigation...")
            links = page.locator("a").all()
            print(f"   - Found {len(links)} navigation links")
            
            # Pause between iterations
            print("\nPausing before next iteration...")
            page.wait_for_timeout(5000)
            
        except Exception as e:
            print(f"   ! Error during demo: {str(e)}")
            page.screenshot(path=f"error_iteration_{iteration + 1}.png")
            page.wait_for_timeout(3000)
    
    print("\n=== Demo Loop Complete ===")
    print("Check the screenshots for visual documentation")
    
    # Keep browser open for manual inspection
    print("\nKeeping browser open for 30 seconds for manual inspection...")
    page.wait_for_timeout(30000) 