import pytest
from surveychat_app.models import Survey, Question, DBSurvey, SurveyResponse
import uuid
from datetime import datetime

class TestSurveyModel:
    """Test the Survey Reflex model"""
    
    def test_survey_creation(self):
        """Test creating a Survey model"""
        survey = Survey(
            id="test-id",
            title="Test Survey",
            description="A test survey",
            topic="testing"
        )
        
        assert survey.id == "test-id"
        assert survey.title == "Test Survey"
        assert survey.description == "A test survey"
        assert survey.topic == "testing"
        assert survey.is_published == False  # Default value
        assert survey.welcome_title == ""  # Default value
    
    def test_survey_defaults(self):
        """Test Survey model default values"""
        survey = Survey()
        
        assert survey.id == ""
        assert survey.title == ""
        assert survey.description == ""
        assert survey.welcome_title == ""
        assert survey.welcome_message == ""
        assert survey.thank_you_message == ""
        assert survey.topic == ""
        assert survey.is_published == False
        assert survey.created_at == ""
    
    def test_survey_with_all_fields(self):
        """Test Survey model with all fields"""
        survey = Survey(
            id="survey-123",
            title="Complete Survey",
            description="A complete survey description",
            welcome_title="Welcome Title",
            welcome_message="Welcome message",
            thank_you_message="Thank you message",
            topic="complete_testing",
            is_published=True,
            created_at="2024-01-01 00:00"
        )
        
        assert survey.id == "survey-123"
        assert survey.title == "Complete Survey"
        assert survey.description == "A complete survey description"
        assert survey.welcome_title == "Welcome Title"
        assert survey.welcome_message == "Welcome message"
        assert survey.thank_you_message == "Thank you message"
        assert survey.topic == "complete_testing"
        assert survey.is_published == True
        assert survey.created_at == "2024-01-01 00:00"

class TestQuestionModel:
    """Test the Question Reflex model"""
    
    def test_question_creation(self):
        """Test creating a Question model"""
        question = Question(
            id="q1",
            question_text="What is your name?",
            question_type="text",
            ordinal=1,
            required=True
        )
        
        assert question.id == "q1"
        assert question.question_text == "What is your name?"
        assert question.question_type == "text"
        assert question.ordinal == 1
        assert question.required == True
    
    def test_question_defaults(self):
        """Test Question model default values"""
        question = Question()
        
        assert question.id == ""
        assert question.question_text == ""
        assert question.question_type == "text"
        assert question.ordinal == 1
        assert question.required == False
        assert question.description == ""
        assert question.options == []
        assert question.min_value == 1
        assert question.max_value == 5
    
    def test_question_with_options(self):
        """Test Question model with options"""
        question = Question(
            id="q2",
            question_text="What is your favorite color?",
            question_type="radio",
            options=["Red", "Blue", "Green"],
            required=True
        )
        
        assert question.question_type == "radio"
        assert question.options == ["Red", "Blue", "Green"]
        assert len(question.options) == 3
    
    def test_rating_question(self):
        """Test Question model for rating type"""
        question = Question(
            id="q3",
            question_text="Rate your satisfaction",
            question_type="rating",
            min_value=1,
            max_value=10,
            required=True
        )
        
        assert question.question_type == "rating"
        assert question.min_value == 1
        assert question.max_value == 10
    
    def test_textarea_question(self):
        """Test Question model for textarea type"""
        question = Question(
            id="q4",
            question_text="Please provide feedback",
            question_type="textarea",
            description="Detailed feedback please",
            required=False
        )
        
        assert question.question_type == "textarea"
        assert question.description == "Detailed feedback please"
        assert question.required == False

class TestDatabaseModels:
    """Test the SQLAlchemy database models"""
    
    def test_db_survey_creation(self, db_session):
        """Test creating a DBSurvey in the database"""
        survey = DBSurvey(
            id="db-test-survey",
            title="Database Test Survey",
            description="Testing database operations",
            is_published=False,
            questions=[
                {
                    "id": "q1",
                    "question_text": "Test question",
                    "question_type": "text",
                    "ordinal": 1,
                    "required": True
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Retrieve and verify
        retrieved = db_session.query(DBSurvey).filter(DBSurvey.id == "db-test-survey").first()
        
        assert retrieved is not None
        assert retrieved.title == "Database Test Survey"
        assert retrieved.description == "Testing database operations"
        assert retrieved.is_published == False
        assert retrieved.questions is not None
        assert len(retrieved.questions) == 1
        assert retrieved.questions[0]["question_text"] == "Test question"
    
    def test_db_survey_response_creation(self, db_session):
        """Test creating a SurveyResponse in the database"""
        # First create a survey
        survey = DBSurvey(
            id="survey-for-response",
            title="Survey for Response Test",
            is_published=True
        )
        db_session.add(survey)
        db_session.commit()
        
        # Create a response
        response = SurveyResponse(
            id="response-1",
            survey_id="survey-for-response",
            respondent_name="John Doe",
            respondent_email="john@example.com",
            responses={"q1": "Test answer", "q2": 5}
        )
        
        db_session.add(response)
        db_session.commit()
        
        # Retrieve and verify
        retrieved = db_session.query(SurveyResponse).filter(SurveyResponse.id == "response-1").first()
        
        assert retrieved is not None
        assert retrieved.survey_id == "survey-for-response"
        assert retrieved.respondent_name == "John Doe"
        assert retrieved.respondent_email == "john@example.com"
        assert retrieved.responses == {"q1": "Test answer", "q2": 5}
        assert retrieved.submitted_at is not None
    
    def test_survey_response_relationship(self, db_session):
        """Test the relationship between Survey and SurveyResponse"""
        # Create survey
        survey = DBSurvey(
            id="relationship-test-survey",
            title="Relationship Test",
            is_published=True
        )
        db_session.add(survey)
        db_session.commit()
        
        # Create multiple responses
        response1 = SurveyResponse(
            survey_id="relationship-test-survey",
            respondent_name="User 1",
            responses={"q1": "Answer 1"}
        )
        response2 = SurveyResponse(
            survey_id="relationship-test-survey",
            respondent_name="User 2",
            responses={"q1": "Answer 2"}
        )
        
        db_session.add_all([response1, response2])
        db_session.commit()
        
        # Test relationship
        retrieved_survey = db_session.query(DBSurvey).filter(DBSurvey.id == "relationship-test-survey").first()
        
        assert retrieved_survey is not None
        assert len(retrieved_survey.responses) == 2
        assert retrieved_survey.responses[0].respondent_name in ["User 1", "User 2"]
        assert retrieved_survey.responses[1].respondent_name in ["User 1", "User 2"]

class TestModelValidation:
    """Test model validation and edge cases"""
    
    def test_survey_with_empty_values(self):
        """Test Survey model with empty string values"""
        survey = Survey(
            id="test-empty",
            title="",  # Empty string instead of None
            description=""
        )
        
        # The model should accept empty strings
        assert survey.id == "test-empty"
        assert survey.title == ""
        assert survey.description == ""
    
    def test_question_with_invalid_type(self):
        """Test Question model with edge cases"""
        question = Question(
            id="edge-case",
            question_text="Edge case question",
            question_type="invalid_type",  # Should still work
            ordinal=-1,  # Negative ordinal
            min_value=10,
            max_value=1  # max < min
        )
        
        assert question.question_type == "invalid_type"
        assert question.ordinal == -1
        assert question.min_value == 10
        assert question.max_value == 1
    
    def test_empty_options_list(self):
        """Test Question with empty options list"""
        question = Question(
            question_type="radio",
            options=[]  # Empty options for radio question
        )
        
        assert question.options == []
        assert len(question.options) == 0
    
    def test_large_options_list(self):
        """Test Question with many options"""
        large_options = [f"Option {i}" for i in range(100)]
        question = Question(
            question_type="checkbox",
            options=large_options
        )
        
        assert len(question.options) == 100
        assert question.options[0] == "Option 0"
        assert question.options[99] == "Option 99" 