"""Demo that opens localhost in the browser for VNC viewing"""
import pytest
from playwright.sync_api import Page
import time

def test_localhost_demo(page: Page):
    """Open localhost:3000 in the browser visible through VNC"""
    
    print("\n=== Localhost Demo ===")
    print("This will open http://localhost:3000 in the browser")
    print("You should see this in your VNC window")
    print("Waiting 5 seconds...\n")
    page.wait_for_timeout(5000)
    
    # Try to open localhost:3000
    print("Opening http://localhost:3000...")
    try:
        # Use the host network URL
        page.goto("http://host.docker.internal:3000/", wait_until="domcontentloaded", timeout=30000)
        print("✓ Page loaded!")
    except Exception as e:
        print(f"Failed with host.docker.internal, trying localhost: {e}")
        try:
            page.goto("http://localhost:3000/", wait_until="domcontentloaded", timeout=30000)
            print("✓ Page loaded with localhost!")
        except Exception as e2:
            print(f"Also failed with localhost: {e2}")
            print("Opening a demo page instead...")
            page.goto("https://example.com")
    
    # Keep browser open for interaction
    print("\nBrowser is now open in VNC")
    print("The page will stay open for 5 minutes")
    print("You can interact with it through VNC")
    print("Press Ctrl+C to stop\n")
    
    try:
        for i in range(60):  # 5 minutes
            print(f"Time remaining: {300 - i*5} seconds...", end='\r')
            page.wait_for_timeout(5000)
    except KeyboardInterrupt:
        print("\n\nStopped by user")
    
    print("\nDemo complete!") 