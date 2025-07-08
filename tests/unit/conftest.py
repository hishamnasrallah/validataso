import asyncio
import sys
from datetime import datetime
from pathlib import Path

import pytest

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

# Simple fixtures for unit testing without external dependencies


@pytest.fixture
def sample_survey_data():
    """Sample survey data for unit testing."""
    return {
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


@pytest.fixture
def sample_question_data():
    """Sample question data for unit testing."""
    return {
        "id": "q1",
        "text": "What is your age?",
        "type": "number",
        "required": True,
        "options": [],
        "min_value": 1,
        "max_value": 100,
    }


@pytest.fixture
def sample_response_data():
    """Sample response data for unit testing."""
    return {
        "id": "resp-123",
        "survey_id": "test-survey-123",
        "answers": [
            {"question_id": "q1", "value": "Satisfied"},
            {"question_id": "q2", "value": "Great service!"},
        ],
        "submitted_at": datetime.now(),
        "ip_address": "127.0.0.1",
    }


@pytest.fixture
def mock_database():
    """Mock database for unit testing."""
    return {"surveys": {}, "users": {}, "responses": {}}


@pytest.fixture
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def app_state():
    """Create an AppState instance for testing."""
    from Validata_app.state.app_state import AppState
    return AppState()


# Mock classes for testing
class MockUser:
    def __init__(self, **kwargs):
        self.id = kwargs.get("id", "user-123")
        self.email = kwargs.get("email", "test@example.com")
        self.role = kwargs.get("role", "user")
        self.created_at = kwargs.get("created_at", datetime.now())


class MockSurvey:
    def __init__(self, **kwargs):
        self.id = kwargs.get("id", "survey-123")
        self.title = kwargs.get("title", "Test Survey")
        self.description = kwargs.get("description", "")
        self.questions = kwargs.get("questions", [])
        self.status = kwargs.get("status", "draft")
        self.owner_id = kwargs.get("owner_id", "user-123")
        self.is_public = kwargs.get("is_public", True)
        self.created_at = kwargs.get("created_at", datetime.now())
        self.responses = kwargs.get("responses", [])


class MockResponse:
    def __init__(self, **kwargs):
        self.id = kwargs.get("id", "resp-123")
        self.survey_id = kwargs.get("survey_id", "survey-123")
        self.answers = kwargs.get("answers", [])
        self.submitted_at = kwargs.get("submitted_at", datetime.now())
        self.ip_address = kwargs.get("ip_address", "127.0.0.1")


@pytest.fixture
def mock_user():
    """Create a mock user for testing."""
    return MockUser()


@pytest.fixture
def mock_survey():
    """Create a mock survey for testing."""
    return MockSurvey()


@pytest.fixture
def mock_response():
    """Create a mock response for testing."""
    return MockResponse()
