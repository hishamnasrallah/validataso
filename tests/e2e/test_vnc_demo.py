"""Simple VNC demo to show browser working"""
import pytest
from playwright.sync_api import Page
import time

def test_vnc_demo(page: Page):
    """Simple demo to show VNC working"""
    
    print("Opening Google...")
    page.goto("https://www.google.com")
    page.wait_for_timeout(3000)
    
    print("Typing search query...")
    search_box = page.get_by_role("combobox", name="Search")
    search_box.type("playwright python", delay=100)
    page.wait_for_timeout(2000)
    
    print("Opening Python.org...")
    page.goto("https://www.python.org")
    page.wait_for_timeout(3000)
    
    print("Highlighting the header...")
    page.evaluate("""
        const header = document.querySelector('header');
        if (header) {
            header.style.border = '5px solid red';
            header.style.boxShadow = '0 0 20px red';
        }
    """)
    page.wait_for_timeout(3000)
    
    print("Opening Playwright docs...")
    page.goto("https://playwright.dev")
    page.wait_for_timeout(5000)
    
    print("Demo completed!") 