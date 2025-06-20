#!/usr/bin/env python3
"""Simple browser demo for VNC viewing"""
from playwright.sync_api import sync_playwright
import time

print("Starting VNC Browser Demo...")
print("Make sure you're connected to VNC at vnc://localhost:5900 (password: password)")
print("Starting browser in 3 seconds...")
time.sleep(3)

with sync_playwright() as p:
    # Launch browser with visible UI
    browser = p.chromium.launch(
        headless=False,
        args=['--no-sandbox', '--disable-dev-shm-usage']
    )
    
    # Create a new page
    page = browser.new_page()
    
    print("\nBrowser launched! Opening surveychat...")
    
    # Try different URLs
    urls_to_try = [
        ("http://host.docker.internal:3000", "Surveychat via host.docker.internal"),
        ("http://frontend:3000", "Surveychat via Docker network"),
        ("http://localhost:3000", "Surveychat via localhost"),
        ("https://www.google.com", "Google (fallback)")
    ]
    
    for url, description in urls_to_try:
        print(f"\nTrying {description}...")
        try:
            page.goto(url, timeout=10000)
            print(f"✓ Successfully loaded {description}")
            break
        except Exception as e:
            print(f"✗ Failed: {e}")
    
    print("\nBrowser is now open and visible in VNC")
    print("You can interact with it directly")
    print("Press Ctrl+C to close\n")
    
    # Keep browser open
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClosing browser...")
    
    browser.close()
    print("Demo complete!") 