"""Persistent demo loop for continuous VNC observation"""
import pytest
from playwright.sync_api import Page
import time

def test_surveychat_persistent_loop(page: Page):
    """Persistent demo that runs continuously for VNC observation"""
    
    print("\n=== Surveychat Persistent Demo ===")
    print("Connect to VNC at vnc://localhost:5900 (password: password)")
    print("This demo will run continuously until you stop it (Ctrl+C)")
    print("Waiting 10 seconds for VNC connection...\n")
    page.wait_for_timeout(10000)
    
    # Navigate to the app once
    print("Opening Surveychat application...")
    max_retries = 5
    for i in range(max_retries):
        try:
            page.goto("http://frontend:3000/", wait_until="networkidle", timeout=30000)
            print("✓ Successfully loaded Surveychat!")
            break
        except Exception as e:
            if i < max_retries - 1:
                print(f"Retry {i+1}/{max_retries}: App still starting...")
                page.wait_for_timeout(5000)
            else:
                print(f"Could not connect: {e}")
                return
    
    iteration = 0
    while True:
        iteration += 1
        print(f"\n--- Loop Iteration {iteration} ---")
        
        try:
            # Refresh the page every 5 iterations to show fresh state
            if iteration % 5 == 0:
                print("Refreshing page...")
                page.reload(wait_until="networkidle")
                page.wait_for_timeout(2000)
            
            # Count current elements
            buttons = page.locator("button").count()
            inputs = page.locator("input").count()
            textareas = page.locator("textarea").count()
            print(f"Current page state: {buttons} buttons, {inputs} inputs, {textareas} textareas")
            
            # Highlight elements with different colors each iteration
            colors = ['red', 'blue', 'green', 'purple', 'orange']
            color = colors[iteration % len(colors)]
            
            page.evaluate(f"""
                // Remove previous highlights
                document.querySelectorAll('*').forEach(el => {{
                    if (el.style.customHighlight) {{
                        el.style.border = '';
                        el.style.boxShadow = '';
                        el.style.backgroundColor = '';
                        el.style.customHighlight = '';
                    }}
                }});
                
                // Highlight buttons
                document.querySelectorAll('button').forEach(btn => {{
                    btn.style.border = '3px solid {color}';
                    btn.style.boxShadow = '0 0 15px {color}';
                    btn.style.customHighlight = 'true';
                }});
                
                // Highlight inputs
                document.querySelectorAll('input, textarea').forEach(input => {{
                    input.style.border = '3px solid {color}';
                    input.style.boxShadow = '0 0 10px {color}';
                    input.style.customHighlight = 'true';
                }});
                
                // Add pulsing effect
                document.querySelectorAll('button').forEach(btn => {{
                    btn.style.transition = 'all 0.5s ease';
                    btn.style.transform = 'scale(1.02)';
                    setTimeout(() => {{
                        btn.style.transform = 'scale(1)';
                    }}, 500);
                }});
            """)
            
            # Show current URL
            current_url = page.url
            print(f"Current URL: {current_url}")
            
            # Check for specific elements
            if page.locator("button:has-text('Login')").count() > 0:
                print("✓ Login button is visible")
            
            if page.locator("button:has-text('Sign Up')").count() > 0:
                print("✓ Sign Up button is visible")
                
            if page.locator("text=Create Survey").count() > 0:
                print("✓ Survey creation option available")
                
            if page.locator("textarea").count() > 0 or page.locator("input[placeholder*='chat' i]").count() > 0:
                print("✓ Chat interface is present")
            
            # Add timestamp overlay
            page.evaluate(f"""
                // Remove old timestamp
                const oldTimestamp = document.getElementById('vnc-timestamp');
                if (oldTimestamp) oldTimestamp.remove();
                
                // Add new timestamp
                const timestamp = document.createElement('div');
                timestamp.id = 'vnc-timestamp';
                timestamp.innerHTML = 'VNC Demo - Iteration {iteration} - ' + new Date().toLocaleTimeString();
                timestamp.style.cssText = `
                    position: fixed;
                    top: 10px;
                    right: 10px;
                    background: rgba(0,0,0,0.8);
                    color: white;
                    padding: 10px;
                    border-radius: 5px;
                    font-family: monospace;
                    z-index: 10000;
                    font-size: 14px;
                `;
                document.body.appendChild(timestamp);
            """)
            
            # Take periodic screenshots
            if iteration % 10 == 0:
                screenshot_name = f"demo_loop_{iteration}.png"
                page.screenshot(path=screenshot_name)
                print(f"Screenshot saved: {screenshot_name}")
            
            # Wait before next iteration
            print("Waiting 5 seconds before next iteration...")
            print("(You can interact with the app during this time)")
            page.wait_for_timeout(5000)
            
        except KeyboardInterrupt:
            print("\n\nDemo interrupted by user.")
            print("Final screenshot: surveychat_final_state.png")
            page.screenshot(path="surveychat_final_state.png")
            break
        except Exception as e:
            print(f"Error in iteration {iteration}: {str(e)}")
            print("Continuing with next iteration...")
            page.wait_for_timeout(3000)
    
    print("\n=== Demo Session Ended ===")
    print("Thank you for using the Surveychat VNC demo!") 