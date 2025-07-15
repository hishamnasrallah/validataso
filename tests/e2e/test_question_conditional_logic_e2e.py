import pytest
import asyncio
from playwright.async_api import async_playwright, Page, BrowserContext
import json
from typing import Dict, Any, List
import os
import time

# Base URL for testing
BASE_URL = os.getenv('BASE_URL', 'http://localhost:3000')
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:8000')

@pytest.fixture(scope="session")
async def browser_context():
    """Create browser context for testing"""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={'width': 1280, 'height': 720},
            ignore_https_errors=True
        )
        yield context
        await context.close()
        await browser.close()

@pytest.fixture
async def page(browser_context):
    """Create a new page for each test"""
    page = await browser_context.new_page()
    yield page
    await page.close()

@pytest.fixture
async def authenticated_page(page: Page):
    """Create an authenticated page"""
    # Navigate to login page
    await page.goto(f"{BASE_URL}/auth/login")
    
    # Fill login form
    await page.fill('input[name="email"]', 'test@example.com')
    await page.fill('input[name="password"]', 'testpass123')
    
    # Click login button
    await page.click('button[type="submit"]')
    
    # Wait for redirect to dashboard
    await page.wait_for_url(f"{BASE_URL}/dashboard")
    
    return page

@pytest.mark.e2e
class TestConditionalLogicSurveyCreation:
    """Test creating surveys with conditional logic through UI"""
    
    async def test_create_survey_with_end_survey_conditions(self, authenticated_page: Page):
        """Test creating survey with end survey conditions"""
        page = authenticated_page
        
        # Navigate to survey creation
        await page.goto(f"{BASE_URL}/surveys/create")
        
        # Fill basic survey info
        await page.fill('input[name="title"]', 'Conditional Survey - End Early')
        await page.fill('textarea[name="description"]', 'Testing end survey conditions')
        
        # Add first question
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Are you satisfied with our service?')
        await page.select_option('select[data-testid="question-type-0"]', 'single_choice')
        
        # Add options
        await page.click('button[data-testid="add-option-0"]')
        await page.fill('input[data-testid="option-0-0"]', 'Very Satisfied')
        await page.fill('input[data-testid="option-0-1"]', 'Satisfied')
        await page.click('button[data-testid="add-option-0"]')
        await page.fill('input[data-testid="option-0-2"]', 'Dissatisfied')
        
        # Add conditional logic
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Dissatisfied')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_survey')
        await page.fill('input[data-testid="condition-message-0-0"]', 'Thank you for your feedback. We will contact you.')
        
        # Add second question
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-1"]', 'What did you like most?')
        await page.select_option('select[data-testid="question-type-1"]', 'text')
        
        # Save survey
        await page.click('button[data-testid="save-survey"]')
        
        # Wait for success message
        await page.wait_for_selector('[data-testid="success-message"]')
        
        # Verify survey was created
        success_text = await page.text_content('[data-testid="success-message"]')
        assert 'Survey created successfully' in success_text
    
    async def test_create_survey_with_skip_conditions(self, authenticated_page: Page):
        """Test creating survey with skip to question conditions"""
        page = authenticated_page
        
        await page.goto(f"{BASE_URL}/surveys/create")
        
        # Create survey with skip logic
        await page.fill('input[name="title"]', 'Conditional Survey - Skip Questions')
        await page.fill('textarea[name="description"]', 'Testing skip conditions')
        
        # Question 1: Customer type
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Are you a new customer?')
        await page.select_option('select[data-testid="question-type-0"]', 'single_choice')
        
        await page.click('button[data-testid="add-option-0"]')
        await page.fill('input[data-testid="option-0-0"]', 'Yes')
        await page.fill('input[data-testid="option-0-1"]', 'No')
        
        # Question 2: For existing customers
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-1"]', 'How long have you been a customer?')
        await page.select_option('select[data-testid="question-type-1"]', 'text')
        
        # Question 3: For new customers
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-2"]', 'How did you hear about us?')
        await page.select_option('select[data-testid="question-type-2"]', 'text')
        
        # Add skip condition to question 1
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Yes')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'skip_to_question')
        await page.select_option('select[data-testid="condition-target-0-0"]', 'Question 3')
        
        # Save survey
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
        
        # Verify creation
        success_text = await page.text_content('[data-testid="success-message"]')
        assert 'Survey created successfully' in success_text
    
    async def test_create_survey_with_count_based_conditions(self, authenticated_page: Page):
        """Test creating survey with count-based conditions"""
        page = authenticated_page
        
        await page.goto(f"{BASE_URL}/surveys/create")
        
        # Create survey with count limits
        await page.fill('input[name="title"]', 'Conditional Survey - Count Limits')
        await page.fill('textarea[name="description"]', 'Testing count-based conditions')
        
        # Add question with count condition
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Please provide feedback')
        await page.select_option('select[data-testid="question-type-0"]', 'text')
        
        # Add count-based condition
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Any Answer')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_after_count')
        await page.fill('input[data-testid="condition-count-0-0"]', '3')
        await page.fill('input[data-testid="condition-message-0-0"]', 'Thank you for your detailed feedback!')
        
        # Save survey
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')

@pytest.mark.e2e
class TestConditionalLogicSurveyTaking:
    """Test taking surveys with conditional logic"""
    
    async def test_survey_end_early_flow(self, page: Page, authenticated_page: Page):
        """Test survey ending early based on conditions"""
        # First create a survey with end condition
        await self._create_test_survey_with_end_condition(authenticated_page)
        
        # Get survey URL
        survey_url = await self._get_survey_public_url(authenticated_page)
        
        # Take survey as anonymous user
        await page.goto(survey_url)
        
        # Wait for survey to load
        await page.wait_for_selector('[data-testid="survey-question"]')
        
        # Answer first question with trigger value
        await page.click('[data-testid="option-dissatisfied"]')
        await page.click('button[data-testid="next-question"]')
        
        # Should see end message instead of next question
        await page.wait_for_selector('[data-testid="survey-end-message"]')
        
        end_message = await page.text_content('[data-testid="survey-end-message"]')
        assert 'Thank you for your feedback' in end_message
        
        # Verify no next question button
        next_button = await page.query_selector('button[data-testid="next-question"]')
        assert next_button is None
    
    async def test_survey_skip_question_flow(self, page: Page, authenticated_page: Page):
        """Test skipping questions based on conditions"""
        # Create survey with skip condition
        await self._create_test_survey_with_skip_condition(authenticated_page)
        
        # Get survey URL
        survey_url = await self._get_survey_public_url(authenticated_page)
        
        # Take survey
        await page.goto(survey_url)
        await page.wait_for_selector('[data-testid="survey-question"]')
        
        # Answer first question with skip trigger
        await page.click('[data-testid="option-yes"]')
        await page.click('button[data-testid="next-question"]')
        
        # Should skip to question 3 (bypassing question 2)
        await page.wait_for_selector('[data-testid="survey-question"]')
        
        question_text = await page.text_content('[data-testid="question-text"]')
        assert 'How did you hear about us?' in question_text
        
        # Verify question 2 was skipped
        progress_indicator = await page.text_content('[data-testid="progress-indicator"]')
        assert 'Question 2 of 3' in progress_indicator
    
    async def test_survey_count_limit_flow(self, page: Page, authenticated_page: Page):
        """Test survey ending after answer count limit"""
        # Create survey with count limit
        await self._create_test_survey_with_count_limit(authenticated_page)
        
        survey_url = await self._get_survey_public_url(authenticated_page)
        
        # Take survey
        await page.goto(survey_url)
        
        # Answer the question multiple times up to limit
        for i in range(3):
            await page.wait_for_selector('[data-testid="survey-question"]')
            await page.fill('input[data-testid="text-input"]', f'Answer {i+1}')
            await page.click('button[data-testid="next-question"]')
        
        # Should see end message after 3 answers
        await page.wait_for_selector('[data-testid="survey-end-message"]')
        
        end_message = await page.text_content('[data-testid="survey-end-message"]')
        assert 'Thank you for your detailed feedback!' in end_message
    
    async def test_complex_conditional_navigation(self, page: Page, authenticated_page: Page):
        """Test complex conditional navigation scenarios"""
        # Create survey with multiple conditional paths
        await self._create_complex_conditional_survey(authenticated_page)
        
        survey_url = await self._get_survey_public_url(authenticated_page)
        
        # Test Path 1: Skip to end
        await page.goto(survey_url)
        await page.wait_for_selector('[data-testid="survey-question"]')
        
        await page.click('[data-testid="option-very-dissatisfied"]')
        await page.click('button[data-testid="next-question"]')
        
        # Should end survey immediately
        await page.wait_for_selector('[data-testid="survey-end-message"]')
        
        # Test Path 2: Skip to different question
        await page.goto(survey_url)
        await page.wait_for_selector('[data-testid="survey-question"]')
        
        await page.click('[data-testid="option-dissatisfied"]')
        await page.click('button[data-testid="next-question"]')
        
        # Should skip to feedback question
        await page.wait_for_selector('[data-testid="survey-question"]')
        question_text = await page.text_content('[data-testid="question-text"]')
        assert 'How can we improve?' in question_text
    
    # Helper methods
    async def _create_test_survey_with_end_condition(self, page: Page):
        """Helper to create survey with end condition"""
        await page.goto(f"{BASE_URL}/surveys/create")
        
        await page.fill('input[name="title"]', 'E2E Test - End Early')
        await page.fill('textarea[name="description"]', 'Testing end survey condition')
        
        # Add question with end condition
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'How satisfied are you?')
        await page.select_option('select[data-testid="question-type-0"]', 'single_choice')
        
        await page.click('button[data-testid="add-option-0"]')
        await page.fill('input[data-testid="option-0-0"]', 'Satisfied')
        await page.fill('input[data-testid="option-0-1"]', 'Dissatisfied')
        
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Dissatisfied')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_survey')
        await page.fill('input[data-testid="condition-message-0-0"]', 'Thank you for your feedback. We will contact you.')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
    
    async def _create_test_survey_with_skip_condition(self, page: Page):
        """Helper to create survey with skip condition"""
        await page.goto(f"{BASE_URL}/surveys/create")
        
        await page.fill('input[name="title"]', 'E2E Test - Skip Questions')
        
        # Add questions with skip logic
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Are you a new customer?')
        await page.select_option('select[data-testid="question-type-0"]', 'single_choice')
        
        await page.click('button[data-testid="add-option-0"]')
        await page.fill('input[data-testid="option-0-0"]', 'Yes')
        await page.fill('input[data-testid="option-0-1"]', 'No')
        
        # Add more questions
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-1"]', 'How long have you been a customer?')
        
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-2"]', 'How did you hear about us?')
        
        # Add skip condition
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Yes')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'skip_to_question')
        await page.select_option('select[data-testid="condition-target-0-0"]', 'Question 3')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
    
    async def _create_test_survey_with_count_limit(self, page: Page):
        """Helper to create survey with count limit"""
        await page.goto(f"{BASE_URL}/surveys/create")
        
        await page.fill('input[name="title"]', 'E2E Test - Count Limit')
        
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Please provide feedback')
        await page.select_option('select[data-testid="question-type-0"]', 'text')
        
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Any Answer')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_after_count')
        await page.fill('input[data-testid="condition-count-0-0"]', '3')
        await page.fill('input[data-testid="condition-message-0-0"]', 'Thank you for your detailed feedback!')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
    
    async def _create_complex_conditional_survey(self, page: Page):
        """Helper to create complex conditional survey"""
        await page.goto(f"{BASE_URL}/surveys/create")
        
        await page.fill('input[name="title"]', 'E2E Test - Complex Conditions')
        
        # Question 1 with multiple conditions
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Rate your satisfaction')
        await page.select_option('select[data-testid="question-type-0"]', 'single_choice')
        
        await page.click('button[data-testid="add-option-0"]')
        await page.fill('input[data-testid="option-0-0"]', 'Very Satisfied')
        await page.fill('input[data-testid="option-0-1"]', 'Satisfied')
        await page.fill('input[data-testid="option-0-2"]', 'Dissatisfied')
        await page.fill('input[data-testid="option-0-3"]', 'Very Dissatisfied')
        
        # Add multiple conditions
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Very Dissatisfied')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_survey')
        await page.fill('input[data-testid="condition-message-0-0"]', 'We apologize for your experience')
        
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-1"]', 'Dissatisfied')
        await page.select_option('select[data-testid="condition-action-0-1"]', 'skip_to_question')
        
        # Add more questions
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-1"]', 'What did you like?')
        
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-2"]', 'How can we improve?')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
    
    async def _get_survey_public_url(self, page: Page) -> str:
        """Helper to get public survey URL"""
        # Navigate to surveys list
        await page.goto(f"{BASE_URL}/surveys")
        
        # Click on the first survey
        await page.click('[data-testid="survey-item"]:first-child')
        
        # Get public URL
        await page.click('button[data-testid="get-public-url"]')
        
        # Copy URL from modal
        public_url = await page.get_attribute('[data-testid="public-url-input"]', 'value')
        
        return public_url

@pytest.mark.e2e
class TestConditionalLogicSurveyManagement:
    """Test managing surveys with conditional logic"""
    
    async def test_edit_survey_conditions(self, authenticated_page: Page):
        """Test editing conditional logic in existing survey"""
        page = authenticated_page
        
        # Create survey first
        await page.goto(f"{BASE_URL}/surveys/create")
        await page.fill('input[name="title"]', 'Edit Conditions Test')
        
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Test question')
        await page.select_option('select[data-testid="question-type-0"]', 'text')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
        
        # Navigate to edit
        await page.goto(f"{BASE_URL}/surveys")
        await page.click('[data-testid="survey-item"]:first-child')
        await page.click('button[data-testid="edit-survey"]')
        
        # Add condition to existing question
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Any Answer')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_survey')
        await page.fill('input[data-testid="condition-message-0-0"]', 'Survey ended')
        
        # Save changes
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
        
        # Verify condition was saved
        await page.reload()
        condition_section = await page.query_selector('[data-testid="condition-0-0"]')
        assert condition_section is not None
    
    async def test_delete_survey_conditions(self, authenticated_page: Page):
        """Test deleting conditional logic"""
        page = authenticated_page
        
        # Create survey with condition
        await page.goto(f"{BASE_URL}/surveys/create")
        await page.fill('input[name="title"]', 'Delete Conditions Test')
        
        await page.click('button[data-testid="add-question"]')
        await page.fill('input[data-testid="question-text-0"]', 'Test question')
        
        await page.click('button[data-testid="add-condition-0"]')
        await page.select_option('select[data-testid="condition-answer-0-0"]', 'Any Answer')
        await page.select_option('select[data-testid="condition-action-0-0"]', 'end_survey')
        await page.fill('input[data-testid="condition-message-0-0"]', 'Test message')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
        
        # Edit and delete condition
        await page.goto(f"{BASE_URL}/surveys")
        await page.click('[data-testid="survey-item"]:first-child')
        await page.click('button[data-testid="edit-survey"]')
        
        # Delete condition
        await page.click('button[data-testid="delete-condition-0-0"]')
        
        # Confirm deletion
        await page.click('button[data-testid="confirm-delete"]')
        
        # Save changes
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
        
        # Verify condition was deleted
        await page.reload()
        condition_section = await page.query_selector('[data-testid="condition-0-0"]')
        assert condition_section is None

@pytest.mark.e2e
class TestConditionalLogicPerformance:
    """Test performance of conditional logic in UI"""
    
    async def test_large_survey_with_many_conditions(self, authenticated_page: Page):
        """Test performance with large survey with many conditions"""
        page = authenticated_page
        
        await page.goto(f"{BASE_URL}/surveys/create")
        await page.fill('input[name="title"]', 'Performance Test Survey')
        
        # Add 10 questions with multiple conditions each
        for i in range(10):
            await page.click('button[data-testid="add-question"]')
            await page.fill(f'input[data-testid="question-text-{i}"]', f'Question {i+1}')
            await page.select_option(f'select[data-testid="question-type-{i}"]', 'single_choice')
            
            # Add options
            await page.click(f'button[data-testid="add-option-{i}"]')
            await page.fill(f'input[data-testid="option-{i}-0"]', 'Option 1')
            await page.fill(f'input[data-testid="option-{i}-1"]', 'Option 2')
            
            # Add multiple conditions
            for j in range(3):
                await page.click(f'button[data-testid="add-condition-{i}"]')
                await page.select_option(f'select[data-testid="condition-answer-{i}-{j}"]', f'Option {j%2 + 1}')
                await page.select_option(f'select[data-testid="condition-action-{i}-{j}"]', 'end_survey')
                await page.fill(f'input[data-testid="condition-message-{i}-{j}"]', f'Message {j+1}')
        
        # Measure save time
        start_time = time.time()
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
        end_time = time.time()
        
        save_time = end_time - start_time
        
        # Should save within reasonable time (less than 10 seconds)
        assert save_time < 10.0
    
    async def test_rapid_condition_evaluation_during_survey(self, page: Page, authenticated_page: Page):
        """Test rapid condition evaluation during survey taking"""
        # Create survey with many conditions
        await self._create_performance_test_survey(authenticated_page)
        
        survey_url = await self._get_survey_public_url(authenticated_page)
        
        # Take survey and measure response time
        await page.goto(survey_url)
        
        # Answer questions rapidly
        for i in range(5):
            start_time = time.time()
            
            await page.wait_for_selector('[data-testid="survey-question"]')
            await page.click('[data-testid="option-1"]')
            await page.click('button[data-testid="next-question"]')
            
            end_time = time.time()
            response_time = end_time - start_time
            
            # Each question should respond within 2 seconds
            assert response_time < 2.0
    
    async def _create_performance_test_survey(self, page: Page):
        """Helper to create performance test survey"""
        await page.goto(f"{BASE_URL}/surveys/create")
        await page.fill('input[name="title"]', 'Performance Test')
        
        # Add questions with conditions
        for i in range(5):
            await page.click('button[data-testid="add-question"]')
            await page.fill(f'input[data-testid="question-text-{i}"]', f'Performance Question {i+1}')
            await page.select_option(f'select[data-testid="question-type-{i}"]', 'single_choice')
            
            await page.click(f'button[data-testid="add-option-{i}"]')
            await page.fill(f'input[data-testid="option-{i}-0"]', 'Option 1')
            await page.fill(f'input[data-testid="option-{i}-1"]', 'Option 2')
            
            # Add condition
            await page.click(f'button[data-testid="add-condition-{i}"]')
            await page.select_option(f'select[data-testid="condition-answer-{i}-0"]', 'Option 2')
            await page.select_option(f'select[data-testid="condition-action-{i}-0"]', 'end_survey')
            await page.fill(f'input[data-testid="condition-message-{i}-0"]', 'End message')
        
        await page.click('button[data-testid="save-survey"]')
        await page.wait_for_selector('[data-testid="success-message"]')
    
    async def _get_survey_public_url(self, page: Page) -> str:
        """Helper to get survey public URL"""
        await page.goto(f"{BASE_URL}/surveys")
        await page.click('[data-testid="survey-item"]:first-child')
        await page.click('button[data-testid="get-public-url"]')
        
        public_url = await page.get_attribute('[data-testid="public-url-input"]', 'value')
        return public_url 