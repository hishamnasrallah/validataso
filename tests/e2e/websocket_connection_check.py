#!/usr/bin/env python3

import asyncio
import logging
from playwright.async_api import async_playwright

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def check_websocket_connection():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Enable console logging
        page.on("console", lambda msg: logger.info(f"CONSOLE: {msg.text}"))
        page.on("pageerror", lambda error: logger.error(f"PAGE ERROR: {error}"))
        
        # Navigate to the frontend using container network address
        logger.info("Navigating to frontend...")
        await page.goto("http://frontend:3000", wait_until="networkidle")
        
        # Wait for any websocket connection attempts
        await page.wait_for_timeout(5000)
        
        # Try to fill login form to trigger websocket connection
        logger.info("Filling login form...")
        await page.fill('input[type="email"]', 'test@example.com')
        await page.fill('input[type="password"]', 'testpassword')
        
        # Click login button
        logger.info("Clicking login button...")
        await page.click('button[type="submit"]')
        
        # Wait for response/error
        await page.wait_for_timeout(10000)
        
        # Check for any error messages on page
        error_elements = await page.query_selector_all('[class*="error"], [class*="Error"]')
        for element in error_elements:
            text = await element.inner_text()
            if text.strip():
                logger.error(f"Error on page: {text}")
        
        # Take screenshot
        await page.screenshot(path="/app/test-results/websocket_debug.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(check_websocket_connection()) 