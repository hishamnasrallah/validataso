import pytest
import os
from typing import Dict, Any

# Base URL for testing - can be overridden by environment variable
BASE_URL = os.environ.get("BASE_URL", "http://api:3000")


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application"""
    return BASE_URL


@pytest.fixture
def sample_survey_data():
    """Sample survey data for testing"""
    return {
        "title": "Test Survey",
        "description": "A test survey for Playwright testing",
        "welcome_title": "Welcome to Test Survey",
        "welcome_message": "Please complete this test survey",
        "thank_you_message": "Thank you for completing the survey",
        "topic": "testing",
        "is_published": False,
        "questions": [
            {
                "id": "q1",
                "question_text": "What is your name?",
                "question_type": "text",
                "ordinal": 1,
                "required": True,
                "description": "Please enter your full name",
                "options": [],
                "min_value": 1,
                "max_value": 5
            },
            {
                "id": "q2",
                "question_text": "How satisfied are you?",
                "question_type": "rating",
                "ordinal": 2,
                "required": True,
                "description": "Rate your satisfaction",
                "options": [],
                "min_value": 1,
                "max_value": 10
            },
            {
                "id": "q3",
                "question_text": "What is your favorite color?",
                "question_type": "radio",
                "ordinal": 3,
                "required": False,
                "description": "Select one color",
                "options": ["Red", "Blue", "Green", "Yellow"],
                "min_value": 1,
                "max_value": 5
            }
        ]
    }


# Pytest configuration
def pytest_configure(config):
    """Configure pytest with custom markers"""
    config.addinivalue_line(
        "markers", "playwright: mark test as a Playwright UI test"
    )
    config.addinivalue_line(
        "markers", "e2e: mark test as an end-to-end test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )


# Configure browser for headed mode when running in VNC
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Override browser launch args for VNC environment"""
    import os
    
    args = {
        **browser_type_launch_args,
    }
    
    # If running in VNC environment, ensure browser is visible
    if os.environ.get("DISPLAY"):
        args["headless"] = False
        args["args"] = ["--no-sandbox", "--disable-dev-shm-usage"]
        
        # Add slow motion for better visibility
        if os.environ.get("PWDEBUG") == "1":
            args["slow_mo"] = 1000
        else:
            args["slow_mo"] = 100
    
    return args


# Configure pytest-playwright
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Override browser context args to ignore HTTPS errors"""
    return {
        **browser_context_args,
        "ignore_https_errors": True,
        "viewport": {"width": 1280, "height": 720},
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Override browser launch args"""
    return {
        **browser_type_launch_args,
        "args": ["--disable-dev-shm-usage", "--no-sandbox"],
    }
