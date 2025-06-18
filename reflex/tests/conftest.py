import os
# Use a file-based SQLite database for tests to ensure it persists across connections
TEST_DB_PATH = "/tmp/test_surveychat.db"
# Ensure we start with a clean database
if os.path.exists(TEST_DB_PATH):
    os.remove(TEST_DB_PATH)

os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB_PATH}"
os.environ["POSTGRES_DB_URL"] = f"sqlite:///{TEST_DB_PATH}"
os.environ["POSTGRES_HOST"] = "localhost"
os.environ["POSTGRES_USER"] = "test"
os.environ["POSTGRES_PASSWORD"] = "test"
os.environ["POSTGRES_DB"] = "test"

import pytest
from surveychat_app.db.session import init_db

# Initialize the database once at the start of the test session
@pytest.fixture(scope="session", autouse=True)
def initialize_database():
    init_db()
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker
import sys
from unittest.mock import MagicMock

# Add the reflex directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from surveychat_app.db.session import Base, get_db
from surveychat_app.main import api
from surveychat_app.state import AppState
from surveychat_app.models import Survey, Question

# If main.api cannot be imported directly due to startup events or other issues,
# you might need to construct a minimal app for testing or mock problematic parts.

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

# Set environment variable to override database URL in app
os.environ["DATABASE_URL"] = SQLALCHEMY_DATABASE_URL

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},  # Needed for SQLite
    poolclass=StaticPool,  # Use StaticPool for SQLite in-memory for tests
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Apply migrations or create tables
# Ensure all models are imported here so Base.metadata knows about them
from surveychat_app.models.user import User  # noqa
from surveychat_app.models.oauth import OAuthAccount  # noqa

Base.metadata.create_all(bind=engine)

# Mock database initialization during tests
@pytest.fixture(autouse=True)
def mock_db_init(monkeypatch):
    monkeypatch.setattr("surveychat_app.db.session.init_db", MagicMock())


@pytest.fixture(scope="function")
def db_session():
    connection = engine.connect()
    transaction = connection.begin()
    # Use the connection for the session
    session = TestingSessionLocal(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            # db_session.close() # Closing is handled by the db_session fixture
            pass

    api.dependency_overrides[get_db] = override_get_db
    test_client = TestClient(api)
    yield test_client
    api.dependency_overrides.clear()  # Clean up overrides


@pytest.fixture
def sample_survey_data():
    """Sample survey data for testing"""
    return {
        "title": "Test Survey",
        "description": "A test survey for unit testing",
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


@pytest.fixture
def sample_response_data():
    """Sample response data for testing"""
    return {
        "survey_id": "test-survey-id",
        "responses": {
            "q1": "John Doe",
            "q2": 8,
            "q3": "Blue"
        },
        "respondent_name": "John Doe",
        "respondent_email": "john@example.com"
    }


@pytest.fixture
def app_state():
    """Create an AppState instance for testing with completely reset state"""
    from surveychat_app.state import AppState
    state = AppState()
    state.reset_all_state()  # Ensure completely clean state for each test
    return state


@pytest.fixture
def sample_survey_model():
    """Create a sample Survey model for testing"""
    return Survey(
        id="test-survey-id",
        title="Test Survey",
        description="A test survey",
        welcome_title="Welcome",
        welcome_message="Please take this survey",
        thank_you_message="Thank you",
        topic="testing",
        is_published=True,
        created_at="2024-01-01 00:00"
    )


@pytest.fixture
def sample_question_model():
    """Create a sample Question model for testing"""
    return Question(
        id="test-question-id",
        question_text="Test question?",
        question_type="text",
        ordinal=1,
        required=True,
        description="A test question",
        options=[],
        min_value=1,
        max_value=5
    ) 