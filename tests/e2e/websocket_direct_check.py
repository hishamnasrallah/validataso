#!/usr/bin/env python3

import asyncio
import logging
from playwright.async_api import async_playwright

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def detailed_websocket_check():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Track network requests
        requests = []
        responses = []
        
        def handle_request(request):
            requests.append(f"REQUEST: {request.method} {request.url}")
            logger.info(f"REQUEST: {request.method} {request.url}")
        
        def handle_response(response):
            responses.append(f"RESPONSE: {response.status} {response.url}")
            logger.info(f"RESPONSE: {response.status} {response.url}")
        
        def handle_request_failed(request):
            logger.error(f"REQUEST FAILED: {request.url} - {request.failure}")
        
        page.on("request", handle_request)
        page.on("response", handle_response)
        page.on("requestfailed", handle_request_failed)
        
        # Enable console logging
        page.on("console", lambda msg: logger.info(f"CONSOLE: {msg.text}"))
        page.on("pageerror", lambda error: logger.error(f"PAGE ERROR: {error}"))
        
        # Navigate to the frontend
        logger.info("Navigating to frontend...")
        await page.goto("http://frontend:3000", wait_until="networkidle")
        
        # Wait for initial load
        await page.wait_for_timeout(3000)
        
        # Check for websocket connections
        logger.info("Checking for websocket connections...")
        ws_connections = await page.evaluate("""
            () => {
                const wsConnections = [];
                // Check if there are any WebSocket objects in the global scope
                if (window.WebSocket) {
                    wsConnections.push('WebSocket constructor available');
                }
                return wsConnections;
            }
        """)
        logger.info(f"WebSocket info: {ws_connections}")
        
        # Try to fill login form
        logger.info("Filling login form...")
        try:
            await page.fill('input[type="email"]', 'test@example.com')
            await page.fill('input[type="password"]', 'testpassword')
            
            # Click login button
            logger.info("Clicking login button...")
            await page.click('button[type="submit"]')
            
            # Wait for any network activity
            await page.wait_for_timeout(5000)
            
        except Exception as e:
            logger.error(f"Error during login: {e}")
        
        # Check for any connection errors in the page
        connection_status = await page.evaluate("""
            () => {
                const errors = [];
                // Check for any error messages in the DOM
                const errorElements = document.querySelectorAll('[class*="error"], [class*="Error"]');
                errorElements.forEach(el => {
                    if (el.textContent.trim()) {
                        errors.push(el.textContent.trim());
                    }
                });
                
                // Check for connection-related elements
                const connectionElements = document.querySelectorAll('[title*="Connection"], [title*="connection"]');
                connectionElements.forEach(el => {
                    if (el.title) {
                        errors.push('Connection element: ' + el.title);
                    }
                });
                
                return errors;
            }
        """)
        
        logger.info(f"Connection status: {connection_status}")
        
        # Take screenshot
        await page.screenshot(path="/app/test-results/detailed_websocket_debug.png")
        
        # Log summary
        logger.info(f"Total requests: {len(requests)}")
        logger.info(f"Total responses: {len(responses)}")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(detailed_websocket_check()) 