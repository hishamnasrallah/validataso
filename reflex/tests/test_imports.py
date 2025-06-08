"""
Test imports to catch import issues early
"""
import pytest

def test_import_surveychat_app():
    """Test that we can import the main app module"""
    try:
        import surveychat_app
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import surveychat_app: {e}")

def test_import_models():
    """Test that we can import all models"""
    try:
        from surveychat_app.models import Survey, Question, DBSurvey, SurveyResponse
        assert Survey is not None
        assert Question is not None
        assert DBSurvey is not None
        assert SurveyResponse is not None
    except ImportError as e:
        pytest.fail(f"Failed to import models: {e}")

def test_import_state():
    """Test that we can import AppState"""
    try:
        from surveychat_app.state import AppState
        assert AppState is not None
    except ImportError as e:
        pytest.fail(f"Failed to import AppState: {e}")

def test_import_api():
    """Test that we can import API modules"""
    try:
        from surveychat_app.api import surveys
        assert surveys is not None
    except ImportError as e:
        pytest.fail(f"Failed to import API modules: {e}")

def test_import_db_session():
    """Test that we can import database session"""
    try:
        from surveychat_app.db.session import get_db, Base
        assert get_db is not None
        assert Base is not None
    except ImportError as e:
        pytest.fail(f"Failed to import database session: {e}")

def test_create_models():
    """Test that we can actually create model instances"""
    from surveychat_app.models import Survey, Question
    
    # Test Survey creation
    survey = Survey(
        id="test-id",
        title="Test Survey",
        description="Test description"
    )
    assert survey.id == "test-id"
    assert survey.title == "Test Survey"
    
    # Test Question creation
    question = Question(
        id="q1",
        question_text="Test question?",
        question_type="text"
    )
    assert question.id == "q1"
    assert question.question_text == "Test question?"

def test_create_app_state():
    """Test that we can create AppState instance"""
    from surveychat_app.state import AppState
    
    state = AppState()
    assert state.current_survey is not None
    assert state.survey_questions is not None
    assert isinstance(state.survey_questions, list)

def test_all_model_attributes():
    """Test that all model attributes are accessible"""
    from surveychat_app.models import Survey, Question
    
    # Test Survey attributes
    survey = Survey()
    assert hasattr(survey, 'id')
    assert hasattr(survey, 'title')
    assert hasattr(survey, 'description')
    assert hasattr(survey, 'welcome_title')
    assert hasattr(survey, 'welcome_message')
    assert hasattr(survey, 'thank_you_message')
    assert hasattr(survey, 'topic')
    assert hasattr(survey, 'is_published')
    assert hasattr(survey, 'created_at')
    
    # Test Question attributes
    question = Question()
    assert hasattr(question, 'id')
    assert hasattr(question, 'question_text')
    assert hasattr(question, 'question_type')
    assert hasattr(question, 'ordinal')
    assert hasattr(question, 'required')
    assert hasattr(question, 'description')
    assert hasattr(question, 'options')
    assert hasattr(question, 'min_value')
    assert hasattr(question, 'max_value') 