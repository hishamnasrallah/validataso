import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add the reflex directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from surveychat_app.db.session import Base, get_db
from surveychat_app.main import api
from surveychat_app.state import AppState
from surveychat_app.models import Survey, Question

# If main.api cannot be imported directly due to startup events or other issues,
# you might need to construct a minimal app for testing or mock problematic parts.

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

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
    """Create an AppState instance for testing - with comprehensive mock"""
    # Since AppState can't be directly instantiated in Reflex,
    # we'll use a mock object for tests that just need the structure
    class MockAppState:
        def __init__(self):
            # Navigation state
            self.current_page = "surveys"
            self.sidebar_collapsed = False
            self.current_view_mode = "builder"
            self.mobile_view = "builder"
            
            # Survey management
            self.current_survey = Survey()
            self.current_survey_id = ""
            self.current_survey_public_url = ""
            self.survey_topic = ""
            self.survey_questions = []
            self.saved_surveys = []
            
            # Mock API URL for tests
            self.API_URL = "http://localhost:8000/api"
            
        def set_view_mode(self, mode):
            self.current_view_mode = mode
            
        def set_mobile_view(self, view):
            self.mobile_view = view
            
        def reset_survey(self):
            self.current_survey = Survey()
            self.survey_questions = []
            
        def select_survey_by_title(self, title):
            for survey in self.saved_surveys:
                if survey.title == title:
                    self.current_survey = survey
                    self.current_survey_id = survey.id
                    break
                    
        def add_question(self, text="New question...", qtype="multiple_choice"):
            import uuid
            question = Question(
                id=str(uuid.uuid4()),
                question_text=text,
                question_type=qtype,
                ordinal=len(self.survey_questions) + 1,
                required=True
            )
            self.survey_questions.append(question)
            
        def delete_question(self, index):
            if 0 <= index < len(self.survey_questions):
                self.survey_questions.pop(index)
                
        def update_question_text(self, index, text):
            if 0 <= index < len(self.survey_questions):
                self.survey_questions[index].question_text = text
                
        def update_question_type(self, index, qtype):
            if 0 <= index < len(self.survey_questions):
                self.survey_questions[index].question_type = qtype
                
        def add_question_option(self, question_index, option_text):
            if 0 <= question_index < len(self.survey_questions):
                self.survey_questions[question_index].options.append(option_text)
                
        def edit_survey(self, survey_id):
            for survey in self.saved_surveys:
                if survey.id == survey_id:
                    self.current_survey = survey
                    self.current_survey_id = survey_id
                    self.current_view_mode = "builder"
                    break
                    
        def duplicate_survey(self, survey_id):
            import uuid
            for survey in self.saved_surveys:
                if survey.id == survey_id:
                    new_survey = Survey(
                        id=str(uuid.uuid4()),
                        title=f"{survey.title} (Copy)",
                        description=survey.description,
                        welcome_title=survey.welcome_title,
                        welcome_message=survey.welcome_message,
                        thank_you_message=survey.thank_you_message,
                        topic=survey.topic,
                        is_published=False,
                        created_at=""
                    )
                    self.saved_surveys.append(new_survey)
                    break
                    
        def delete_survey(self, survey_id):
            self.saved_surveys = [s for s in self.saved_surveys if s.id != survey_id]
            if self.current_survey_id == survey_id:
                self.reset_survey()
                
        def copy_to_clipboard(self, text):
            return True
            
        def load_saved_surveys(self):
            import requests
            try:
                response = requests.get(f"{self.API_URL}/surveys", timeout=10)
                if response.status_code == 200:
                    survey_data = response.json()
                    self.saved_surveys = [
                        Survey(
                            id=s["id"],
                            title=s["title"],
                            description=s["description"],
                            welcome_title=s["welcome_title"],
                            welcome_message=s["welcome_message"],
                            thank_you_message=s["thank_you_message"],
                            topic=s["topic"],
                            is_published=s["is_published"],
                            created_at=s["created_at"]
                        )
                        for s in survey_data
                    ]
            except:
                pass
            
        def save_current_survey(self):
            import requests
            import uuid
            
            if not self.current_survey.title:
                self.current_survey.title = "Survey"
            if not self.current_survey.id:
                self.current_survey.id = str(uuid.uuid4())
                
            survey_data = {
                "id": self.current_survey.id,
                "title": self.current_survey.title,
                "description": self.current_survey.description,
                "welcome_title": self.current_survey.welcome_title,
                "welcome_message": self.current_survey.welcome_message,
                "thank_you_message": self.current_survey.thank_you_message,
                "topic": self.current_survey.topic,
                "is_published": self.current_survey.is_published,
                "questions": [
                    {
                        "id": q.id,
                        "question_text": q.question_text,
                        "question_type": q.question_type,
                        "ordinal": q.ordinal,
                        "required": q.required,
                        "description": q.description,
                        "options": q.options,
                        "min_value": q.min_value,
                        "max_value": q.max_value
                    }
                    for q in self.survey_questions
                ]
            }
            
            try:
                response = requests.post(f"{self.API_URL}/surveys", json=survey_data, timeout=10)
                return response.status_code == 200
            except:
                return False
            
        def publish_survey(self):
            self.current_survey.is_published = True
            self.current_survey_public_url = f"/survey/{self.current_survey.id}"
            return True
            
        def unpublish_survey(self):
            self.current_survey.is_published = False
            self.current_survey_public_url = ""
            return True
            
        def save_survey_results(self):
            """Save survey results (mock implementation)"""
            return True
            
        def complete_survey(self):
            """Complete the survey"""
            return True
            
    return MockAppState()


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