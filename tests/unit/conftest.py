"""Test configuration and fixtures for unit tests."""

import asyncio
import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Generator

import pytest

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

# Configure logging for tests
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@pytest.fixture
def sample_survey_data() -> Dict[str, Any]:
    """Sample survey data for unit testing."""
    survey_data = {
        "id": "test-survey-123",
        "title": "Customer Satisfaction Survey",
        "description": "Please rate our service",
        "questions": [
            {
                "id": "q1",
                "text": "How satisfied are you?",
                "type": "multiple_choice",
                "options": ["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied"],
                "required": True,
            },
            {
                "id": "q2",
                "text": "Additional comments?",
                "type": "text",
                "required": False,
            },
        ],
        "status": "published",
        "owner_id": "user-123",
        "is_public": True,
        "created_at": datetime.now(),
        "responses": [],
    }
    logger.debug(f"Created sample survey data: {survey_data['id']}")
    return survey_data


@pytest.fixture
def sample_question_data() -> Dict[str, Any]:
    """Sample question data for unit testing."""
    question_data = {
        "id": "q1",
        "text": "What is your age?",
        "type": "number",
        "required": True,
        "options": [],
        "min_value": 1,
        "max_value": 100,
    }
    logger.debug(f"Created sample question data: {question_data['id']}")
    return question_data


@pytest.fixture
def sample_response_data() -> Dict[str, Any]:
    """Sample response data for unit testing."""
    response_data = {
        "id": "resp-123",
        "survey_id": "test-survey-123",
        "answers": [
            {"question_id": "q1", "value": "Satisfied"},
            {"question_id": "q2", "value": "Great service!"},
        ],
        "submitted_at": datetime.now(),
        "ip_address": "127.0.0.1",
    }
    logger.debug(f"Created sample response data: {response_data['id']}")
    return response_data


@pytest.fixture
def mock_database() -> Dict[str, Dict[str, Any]]:
    """Mock database for unit testing."""
    db = {"surveys": {}, "users": {}, "responses": {}}
    logger.debug("Created mock database")
    return db


@pytest.fixture
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    logger.debug("Created event loop for test session")
    yield loop
    loop.close()
    logger.debug("Closed event loop")


@pytest.fixture
def app_state() -> Any:
    """Create an AppState instance for testing."""
    from Validata_app.state.app_state import AppState
    state = AppState()
    logger.debug("Created AppState instance for testing")
    return state


class MockUser:
    """Mock user class for testing."""
    
    def __init__(self, **kwargs: Any) -> None:
        self.id = kwargs.get("id", "user-123")
        self.email = kwargs.get("email", "test@example.com")
        self.role = kwargs.get("role", "user")
        self.created_at = kwargs.get("created_at", datetime.now())
        logger.debug(f"Created MockUser: {self.id}")


class MockSurvey:
    """Mock survey class for testing."""
    
    def __init__(self, **kwargs: Any) -> None:
        self.id = kwargs.get("id", "survey-123")
        self.title = kwargs.get("title", "Test Survey")
        self.description = kwargs.get("description", "")
        self.questions = kwargs.get("questions", [])
        self.status = kwargs.get("status", "draft")
        self.owner_id = kwargs.get("owner_id", "user-123")
        self.is_public = kwargs.get("is_public", True)
        self.created_at = kwargs.get("created_at", datetime.now())
        self.responses = kwargs.get("responses", [])
        logger.debug(f"Created MockSurvey: {self.id}")


class MockResponse:
    """Mock response class for testing."""
    
    def __init__(self, **kwargs: Any) -> None:
        self.id = kwargs.get("id", "resp-123")
        self.survey_id = kwargs.get("survey_id", "survey-123")
        self.answers = kwargs.get("answers", [])
        self.submitted_at = kwargs.get("submitted_at", datetime.now())
        self.ip_address = kwargs.get("ip_address", "127.0.0.1")
        logger.debug(f"Created MockResponse: {self.id}")


@pytest.fixture
def mock_user() -> MockUser:
    """Create a mock user for testing."""
    user = MockUser()
    logger.debug(f"Created mock user fixture: {user.id}")
    return user


@pytest.fixture
def mock_survey() -> MockSurvey:
    """Create a mock survey for testing."""
    survey = MockSurvey()
    logger.debug(f"Created mock survey fixture: {survey.id}")
    return survey


@pytest.fixture
def mock_response() -> MockResponse:
    """Create a mock response for testing."""
    response = MockResponse()
    logger.debug(f"Created mock response fixture: {response.id}")
    return response
