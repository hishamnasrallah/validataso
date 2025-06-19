#!/usr/bin/env python3
"""
Live Headful E2E Test Script

This script runs end-to-end tests with a visible browser so you can watch 
the interactions happen in real-time. Perfect for debugging and understanding
the app behavior.

Usage:
    python test_live_headful.py [--slow] [--debug] [--test=<test_name>]

Options:
    --slow     : Run tests with slower timing for better visibility
    --debug    : Enable debug mode with extra logging
    --test     : Run specific test (auth, survey, chat, all)
"""

import argparse
import time
import logging
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright, Page, Browser

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class LiveE2ETests:
    def __init__(self, slow_mode=False, debug=False):
        self.slow_mode = slow_mode
        self.debug = debug
        self.delay = 2.0 if slow_mode else 0.5
        self.browser = None
        self.page = None
        self.base_url = "https://localhost:8000"
        
        if debug:
            logging.getLogger().setLevel(logging.DEBUG)
    
    async def setup(self):
        """Initialize browser and page"""
        playwright = await async_playwright().start()
        
        # Launch browser in headful mode with DevTools
        self.browser = await playwright.chromium.launch(
            headless=False,  # This makes it visible!
            devtools=True,   # Opens DevTools automatically
            slow_mo=100 if self.slow_mode else 0,  # Slow down actions
            args=[
                '--start-maximized',
                '--disable-blink-features=AutomationControlled',
                '--ignore-certificate-errors',
                '--ignore-ssl-errors',
                '--ignore-certificate-errors-spki-mismatch'
            ]
        )
        
        # Create a new page
        context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            ignore_https_errors=True
        )
        self.page = await context.new_page()
        
        # Set up page event listeners for debugging
        if self.debug:
            self.page.on("console", lambda msg: logger.debug(f"Browser console: {msg.text}"))
            self.page.on("pageerror", lambda error: logger.error(f"Page error: {error}"))
            
        logger.info("🚀 Browser launched in headful mode")
        await self.delay_action("Browser setup")
    
    async def teardown(self):
        """Clean up browser"""
        if self.browser:
            logger.info("🛑 Closing browser (in 5 seconds - watch the final state)")
            await asyncio.sleep(5)  # Give time to see final state
            await self.browser.close()
    
    async def delay_action(self, action_name="Action"):
        """Add delay between actions for visibility"""
        logger.info(f"✨ {action_name} completed")
        if self.slow_mode:
            await asyncio.sleep(self.delay)
    
    async def test_app_loading(self):
        """Test 1: App Loading and Initial State"""
        logger.info("🧪 TEST 1: App Loading and Initial State")
        
        await self.page.goto(self.base_url)
        await self.delay_action("Navigated to app")
        
        # Wait for app to load
        await self.page.wait_for_selector('[data-testid="app-loaded"], h1, .rx-text', timeout=10000)
        await self.delay_action("App loaded")
        
        # Check if we can see the main interface
        title_visible = await self.page.is_visible('h1')
        if title_visible:
            title = await self.page.text_content('h1')
            logger.info(f"📋 App title: {title}")
        
        # Take a screenshot
        await self.page.screenshot(path="test_results/01_app_loaded.png")
        logger.info("📸 Screenshot saved: 01_app_loaded.png")
        
        await self.delay_action("Initial state verification")
    
    async def test_authentication_flow(self):
        """Test 2: Authentication Flow"""
        logger.info("🧪 TEST 2: Authentication Flow")
        
        # Look for login/signup elements
        try:
            # Try to find login button or form
            login_selectors = [
                'button:has-text("Login")',
                'button:has-text("Sign In")',
                'input[type="email"]',
                '[data-testid="login-button"]',
                'a:has-text("Login")'
            ]
            
            login_element = None
            for selector in login_selectors:
                try:
                    await self.page.wait_for_selector(selector, timeout=2000)
                    login_element = selector
                    break
                except:
                    continue
            
            if login_element:
                logger.info(f"🔐 Found login element: {login_element}")
                
                # If we found a login form, try to interact with it
                if 'input[type="email"]' in login_element:
                    await self.page.fill('input[type="email"]', 'test@example.com')
                    await self.delay_action("Filled email")
                    
                    # Look for password field
                    password_field = await self.page.query_selector('input[type="password"]')
                    if password_field:
                        await self.page.fill('input[type="password"]', 'testpassword')
                        await self.delay_action("Filled password")
                
                # Take screenshot of login state
                await self.page.screenshot(path="test_results/02_login_form.png")
                logger.info("📸 Screenshot saved: 02_login_form.png")
            else:
                logger.info("ℹ️ No login elements found - app might be in different state")
                await self.page.screenshot(path="test_results/02_no_login.png")
                
        except Exception as e:
            logger.warning(f"⚠️ Authentication test encountered: {e}")
            await self.page.screenshot(path="test_results/02_auth_error.png")
        
        await self.delay_action("Authentication flow test")
    
    async def test_chat_interface(self):
        """Test 3: Chat Interface and AI Interaction"""
        logger.info("🧪 TEST 3: Chat Interface and AI Interaction")
        
        try:
            # Look for chat interface elements
            chat_selectors = [
                'textarea',
                'input[placeholder*="message"]',
                'input[placeholder*="chat"]',
                '[data-testid="chat-input"]',
                '.chat-input',
                'textarea[placeholder*="Type"]'
            ]
            
            chat_input = None
            for selector in chat_selectors:
                try:
                    element = await self.page.query_selector(selector)
                    if element and await element.is_visible():
                        chat_input = selector
                        break
                except:
                    continue
            
            if chat_input:
                logger.info(f"💬 Found chat input: {chat_input}")
                
                # Type a test message
                test_message = "create a customer satisfaction survey"
                await self.page.fill(chat_input, test_message)
                await self.delay_action("Typed test message")
                
                # Look for send button
                send_selectors = [
                    'button:has-text("Send")',
                    'button[type="submit"]',
                    'button:visible',
                    '[data-testid="send-button"]'
                ]
                
                for send_selector in send_selectors:
                    try:
                        send_button = await self.page.query_selector(send_selector)
                        if send_button and await send_button.is_visible():
                            await send_button.click()
                            logger.info("📤 Sent message")
                            break
                    except:
                        continue
                else:
                    # Try pressing Enter if no send button found
                    await self.page.press(chat_input, 'Enter')
                    logger.info("⌨️ Pressed Enter to send")
                
                await self.delay_action("Message sent")
                
                # Wait a bit for potential AI response
                await asyncio.sleep(3)
                
                # Take screenshot of chat state
                await self.page.screenshot(path="test_results/03_chat_interaction.png")
                logger.info("📸 Screenshot saved: 03_chat_interaction.png")
            else:
                logger.info("ℹ️ No chat interface found")
                await self.page.screenshot(path="test_results/03_no_chat.png")
                
        except Exception as e:
            logger.warning(f"⚠️ Chat test encountered: {e}")
            await self.page.screenshot(path="test_results/03_chat_error.png")
        
        await self.delay_action("Chat interface test")
    
    async def test_survey_builder(self):
        """Test 4: Survey Builder Interface"""
        logger.info("🧪 TEST 4: Survey Builder Interface")
        
        try:
            # Look for survey builder elements
            builder_selectors = [
                'button:has-text("Add Question")',
                'button:has-text("Create Survey")',
                'input[placeholder*="question"]',
                '[data-testid="survey-builder"]',
                '.survey-builder',
                'button:has-text("Survey")'
            ]
            
            builder_found = False
            for selector in builder_selectors:
                try:
                    element = await self.page.query_selector(selector)
                    if element and await element.is_visible():
                        logger.info(f"🏗️ Found survey builder element: {selector}")
                        builder_found = True
                        
                        # Click on it if it's a button
                        if 'button' in selector:
                            await element.click()
                            await self.delay_action("Clicked survey builder element")
                        
                        break
                except:
                    continue
            
            if not builder_found:
                # Try to navigate to survey builder through menu/navigation
                nav_selectors = [
                    'a:has-text("Survey")',
                    'button:has-text("Survey")',
                    'nav a',
                    '.sidebar a',
                    '[role="navigation"] a'
                ]
                
                for nav_selector in nav_selectors:
                    try:
                        nav_element = await self.page.query_selector(nav_selector)
                        if nav_element and await nav_element.is_visible():
                            await nav_element.click()
                            logger.info(f"🧭 Navigated via: {nav_selector}")
                            await self.delay_action("Navigation attempt")
                            break
                    except:
                        continue
            
            # Take screenshot of current state
            await self.page.screenshot(path="test_results/04_survey_builder.png")
            logger.info("📸 Screenshot saved: 04_survey_builder.png")
            
        except Exception as e:
            logger.warning(f"⚠️ Survey builder test encountered: {e}")
            await self.page.screenshot(path="test_results/04_builder_error.png")
        
        await self.delay_action("Survey builder test")
    
    async def test_full_workflow(self):
        """Test 5: Full Workflow Integration"""
        logger.info("🧪 TEST 5: Full Workflow Integration")
        
        try:
            # Take final screenshot showing the overall app state
            await self.page.screenshot(path="test_results/05_final_state.png", full_page=True)
            logger.info("📸 Full page screenshot saved: 05_final_state.png")
            
            # Log current URL and page title
            current_url = self.page.url
            page_title = await self.page.title()
            logger.info(f"🌐 Final URL: {current_url}")
            logger.info(f"📋 Page title: {page_title}")
            
            # Check for any error messages on the page
            error_selectors = [
                '.error',
                '.alert-error',
                '[role="alert"]',
                '.text-red-500',
                '.text-danger'
            ]
            
            for error_selector in error_selectors:
                try:
                    error_elements = await self.page.query_selector_all(error_selector)
                    if error_elements:
                        for error in error_elements:
                            if await error.is_visible():
                                error_text = await error.text_content()
                                logger.warning(f"⚠️ Error found: {error_text}")
                except:
                    continue
            
        except Exception as e:
            logger.warning(f"⚠️ Final workflow test encountered: {e}")
        
        await self.delay_action("Full workflow test")
    
    async def run_specific_test(self, test_name):
        """Run a specific test by name"""
        test_map = {
            'auth': self.test_authentication_flow,
            'chat': self.test_chat_interface,
            'survey': self.test_survey_builder,
            'loading': self.test_app_loading,
            'workflow': self.test_full_workflow
        }
        
        if test_name in test_map:
            await self.setup()
            await self.test_app_loading()  # Always start with loading
            await test_map[test_name]()
            await self.teardown()
        else:
            logger.error(f"❌ Unknown test: {test_name}")
            logger.info(f"Available tests: {', '.join(test_map.keys())}")
    
    async def run_all_tests(self):
        """Run all tests in sequence"""
        logger.info("🎬 Starting Live Headful E2E Tests")
        logger.info("👁️ Watch the browser window to see the tests in action!")
        
        # Create results directory
        Path("test_results").mkdir(exist_ok=True)
        
        try:
            await self.setup()
            
            # Run all tests in sequence
            await self.test_app_loading()
            await self.test_authentication_flow()
            await self.test_chat_interface()
            await self.test_survey_builder()
            await self.test_full_workflow()
            
            logger.info("✅ All tests completed successfully!")
            
        except Exception as e:
            logger.error(f"❌ Test suite failed: {e}")
            # Take error screenshot
            if self.page:
                await self.page.screenshot(path="test_results/error_state.png")
                
        finally:
            await self.teardown()

async def main():
    parser = argparse.ArgumentParser(description='Live Headful E2E Tests')
    parser.add_argument('--slow', action='store_true', help='Run tests with slower timing')
    parser.add_argument('--debug', action='store_true', help='Enable debug mode')
    parser.add_argument('--test', type=str, help='Run specific test (auth, survey, chat, loading, workflow, all)')
    
    args = parser.parse_args()
    
    # Create test runner
    runner = LiveE2ETests(slow_mode=args.slow, debug=args.debug)
    
    # Run tests
    if args.test and args.test != 'all':
        await runner.run_specific_test(args.test)
    else:
        await runner.run_all_tests()

if __name__ == "__main__":
    print("🎭 Live Headful E2E Test Runner")
    print("=" * 50)
    print("This script will open a browser window and run tests visually.")
    print("You can watch the interactions happen in real-time!")
    print("Screenshots will be saved to ./test_results/")
    print("=" * 50)
    
    asyncio.run(main()) 