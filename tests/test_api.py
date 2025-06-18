import pytest
from fastapi.testclient import TestClient
from typing import Dict, Any
import uuid
from unittest.mock import patch
import json
from surveychat_app.main import api
from surveychat_app.models import Survey as DBSurvey, Question as DBQuestion, SurveyResponse as DBSurveyResponse
from surveychat_app.schemas.survey import SurveyCreate, SurveyUpdate, SurveyQuestionCreate
from surveychat_app.db.session import get_db, Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from surveychat_app.models import Survey, Question

class TestSurveyAPI:
    """Test survey API endpoints"""

    def test_create_survey(self, client, sample_survey_data):
        """Test creating a new survey"""
        response = client.post("/api/surveys", json=sample_survey_data)
        
        # Debug output
        if response.status_code != 200:
            print(f"Response status: {response.status_code}")
            print(f"Response content: {response.content}")
            print(f"Response text: {response.text}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data["title"] == sample_survey_data["title"]
        assert data["description"] == sample_survey_data["description"]
        assert data["is_published"] == sample_survey_data["is_published"]
        assert len(data["questions"]) == len(sample_survey_data["questions"])
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_survey_with_id(self, client, sample_survey_data):
        """Test creating a survey with a specific ID"""
        # Add a specific ID to the survey data
        survey_data = sample_survey_data.copy()
        test_id = str(uuid.uuid4())
        survey_data["id"] = test_id
        
        response = client.post("/api/surveys", json=survey_data)
        
        # Debug output
        if response.status_code != 200:
            print(f"Response status: {response.status_code}")
            print(f"Response content: {response.content}")
            print(f"Response text: {response.text}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == test_id
        assert data["title"] == survey_data["title"]

    def test_update_existing_survey(self, client, sample_survey_data):
        """Test updating an existing survey"""
        response = client.post("/api/surveys", json=sample_survey_data)
        
        # Debug output for create
        if response.status_code != 200:
            print(f"Create response status: {response.status_code}")
            print(f"Create response content: {response.content}")
            print(f"Create response text: {response.text}")
        
        assert response.status_code == 200
        created_survey = response.json()
        
        # Update the survey
        update_data = sample_survey_data.copy()
        update_data["id"] = created_survey["id"]
        update_data["title"] = "Updated Survey Title"
        update_data["description"] = "Updated description"
        
        response = client.post("/api/surveys", json=update_data)
        
        # Debug output for update
        if response.status_code != 200:
            print(f"Update response status: {response.status_code}")
            print(f"Update response content: {response.content}")
            print(f"Update response text: {response.text}")
        
        assert response.status_code == 200
        
        updated_survey = response.json()
        assert updated_survey["id"] == created_survey["id"]
        assert updated_survey["title"] == "Updated Survey Title"
        assert updated_survey["description"] == "Updated description"

    def test_get_surveys(self, client, sample_survey_data):
        """Test getting all surveys"""
        # First create a survey
        create_response = client.post("/api/surveys", json=sample_survey_data)
        assert create_response.status_code == 200
        
        # Then get all surveys
        response = client.get("/api/surveys")
        assert response.status_code == 200
        
        surveys = response.json()
        assert isinstance(surveys, list)
        assert len(surveys) >= 1
        
        # Check the created survey is in the list
        created_survey = create_response.json()
        survey_ids = [s["id"] for s in surveys]
        assert created_survey["id"] in survey_ids

    def test_get_survey_by_id(self, client, sample_survey_data):
        """Test getting a specific survey by ID"""
        # First create a survey
        create_response = client.post("/api/surveys", json=sample_survey_data)
        assert create_response.status_code == 200
        created_survey = create_response.json()
        
        # Then get it by ID
        response = client.get(f"/api/surveys/{created_survey['id']}")
        assert response.status_code == 200
        
        survey = response.json()
        assert survey["id"] == created_survey["id"]
        assert survey["title"] == sample_survey_data["title"]

    def test_get_nonexistent_survey(self, client):
        """Test getting a survey that doesn't exist"""
        response = client.get("/api/surveys/nonexistent-id")
        assert response.status_code == 404

    def test_delete_survey(self, client, sample_survey_data):
        """Test deleting a survey"""
        # First create a survey
        create_response = client.post("/api/surveys", json=sample_survey_data)
        assert create_response.status_code == 200
        created_survey = create_response.json()
        
        # Then delete it
        response = client.delete(f"/api/surveys/{created_survey['id']}")
        assert response.status_code == 200
        
        # Verify it's deleted
        get_response = client.get(f"/api/surveys/{created_survey['id']}")
        assert get_response.status_code == 404

    def test_delete_nonexistent_survey(self, client):
        """Test deleting a survey that doesn't exist"""
        response = client.delete("/api/surveys/nonexistent-id")
        assert response.status_code == 404

    def test_submit_response(self, client, sample_survey_data, sample_response_data):
        """Test submitting a response to a survey"""
        # First create and publish a survey
        survey_data = sample_survey_data.copy()
        survey_data["is_published"] = True
        create_response = client.post("/api/surveys", json=survey_data)
        assert create_response.status_code == 200
        created_survey = create_response.json()
        
        # Prepare response data
        response_data = sample_response_data.copy()
        response_data["survey_id"] = created_survey["id"]
        
        # Submit response
        response = client.post(f"/api/surveys/{created_survey['id']}/responses", json=response_data)
        assert response.status_code == 200
        
        submitted_response = response.json()
        assert submitted_response["survey_id"] == created_survey["id"]
        assert submitted_response["responses"] == response_data["responses"]
        assert "id" in submitted_response
        assert "submitted_at" in submitted_response

    def test_submit_response_to_unpublished_survey(self, client, sample_survey_data, sample_response_data):
        """Test submitting a response to an unpublished survey should fail"""
        # Create an unpublished survey
        create_response = client.post("/api/surveys", json=sample_survey_data)
        assert create_response.status_code == 200
        created_survey = create_response.json()
        
        # Prepare response data
        response_data = sample_response_data.copy()
        response_data["survey_id"] = created_survey["id"]
        
        # Try to submit response - should fail
        response = client.post(f"/api/surveys/{created_survey['id']}/responses", json=response_data)
        assert response.status_code == 400

    def test_submit_response_to_nonexistent_survey(self, client, sample_response_data):
        """Test submitting a response to a nonexistent survey"""
        response = client.post("/api/surveys/nonexistent-id/responses", json=sample_response_data)
        assert response.status_code == 404

    def test_get_survey_responses(self, client, sample_survey_data, sample_response_data):
        """Test getting all responses for a survey"""
        # First create and publish a survey
        survey_data = sample_survey_data.copy()
        survey_data["is_published"] = True
        create_response = client.post("/api/surveys", json=survey_data)
        assert create_response.status_code == 200
        created_survey = create_response.json()
        
        # Submit a response
        response_data = sample_response_data.copy()
        response_data["survey_id"] = created_survey["id"]
        submit_response = client.post(f"/api/surveys/{created_survey['id']}/responses", json=response_data)
        assert submit_response.status_code == 200
        
        # Get all responses
        response = client.get(f"/api/surveys/{created_survey['id']}/responses")
        assert response.status_code == 200
        
        responses = response.json()
        assert isinstance(responses, list)
        assert len(responses) >= 1
        
        # Check our submitted response is in the list
        submitted_response = submit_response.json()
        response_ids = [r["id"] for r in responses]
        assert submitted_response["id"] in response_ids

    def test_get_responses_for_nonexistent_survey(self, client):
        """Test getting responses for a nonexistent survey"""
        response = client.get("/api/surveys/nonexistent-id/responses")
        assert response.status_code == 404

    def test_survey_validation(self, client):
        """Test survey validation with invalid data"""
        # Test with missing required field
        invalid_data = {
            "description": "Missing title"
        }
        
        response = client.post("/api/surveys", json=invalid_data)
        assert response.status_code == 422  # Validation error

    def test_survey_response_count(self, client, sample_survey_data, sample_response_data):
        """Test that response count is correctly calculated"""
        # Create and publish a survey
        survey_data = sample_survey_data.copy()
        survey_data["is_published"] = True
        create_response = client.post("/api/surveys", json=survey_data)
        assert create_response.status_code == 200
        created_survey = create_response.json()
        
        # Initially should have 0 responses
        assert created_survey["response_count"] == 0
        
        # Submit a response
        response_data = sample_response_data.copy()
        response_data["survey_id"] = created_survey["id"]
        client.post(f"/api/surveys/{created_survey['id']}/responses", json=response_data)
        
        # Get survey again and check response count
        response = client.get(f"/api/surveys/{created_survey['id']}")
        assert response.status_code == 200
        survey = response.json()
        assert survey["response_count"] == 1

    def test_concurrent_survey_creation(self, client, sample_survey_data):
        """Test creating multiple surveys doesn't cause conflicts"""
        responses = []
        
        for i in range(3):
            survey_data = sample_survey_data.copy()
            survey_data["title"] = f"Survey {i}"
            response = client.post("/api/surveys", json=survey_data)
            assert response.status_code == 200
            responses.append(response.json())
        
        # All surveys should have unique IDs
        survey_ids = [r["id"] for r in responses]
        assert len(set(survey_ids)) == 3  # All unique

class TestAPIValidation:
    """Test API input validation and error handling"""
    
    def test_create_survey_missing_title(self, client):
        """Test creating a survey without a title"""
        invalid_data = {
            "description": "Survey without title",
            "is_published": False,
            "questions": []
        }
        
        response = client.post("/api/surveys", json=invalid_data)
        
        assert response.status_code == 422  # Validation error
    
    def test_create_survey_invalid_json(self, client):
        """Test creating a survey with invalid JSON"""
        response = client.post(
            "/api/surveys", 
            data="invalid json",
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 422
    
    def test_submit_response_missing_required_fields(self, client, sample_survey_data):
        """Test submitting a response with missing required fields"""
        # Create and publish a survey
        sample_survey_data["is_published"] = True
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Submit incomplete response data
        incomplete_data = {
            "survey_id": survey_id
            # Missing responses field
        }
        
        response = client.post(f"/api/surveys/{survey_id}/responses", json=incomplete_data)
        
        assert response.status_code == 422  # Validation error
    
    def test_submit_response_with_optional_fields_missing(self, client, sample_survey_data):
        """Test submitting a response with only required fields"""
        # Create and publish a survey
        sample_survey_data["is_published"] = True
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Submit minimal response data
        minimal_data = {
            "survey_id": survey_id,
            "responses": {"q1": "Anonymous answer"}
            # No respondent_name or respondent_email
        }
        
        response = client.post(f"/api/surveys/{survey_id}/responses", json=minimal_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["respondent_name"] is None
        assert data["respondent_email"] is None
        assert data["responses"] == {"q1": "Anonymous answer"}

class TestAPIPerformance:
    """Test API performance and edge cases"""
    
    def test_large_survey_creation(self, client):
        """Test creating a survey with many questions"""
        large_survey = {
            "title": "Large Survey",
            "description": "A survey with many questions",
            "is_published": False,
            "questions": [
                {
                    "id": f"q{i}",
                    "question_text": f"Question {i}",
                    "question_type": "text",
                    "ordinal": i,
                    "required": True,
                    "description": f"Description for question {i}",
                    "options": [],
                    "min_value": 1,
                    "max_value": 5
                }
                for i in range(50)  # 50 questions
            ]
        }
        
        response = client.post("/api/surveys", json=large_survey)
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["questions"]) == 50
        assert data["title"] == "Large Survey"
    
    def test_survey_with_large_question_options(self, client):
        """Test creating a survey with questions that have many options"""
        survey_with_many_options = {
            "title": "Survey with Many Options",
            "description": "A survey with questions that have many options",
            "is_published": False,
            "questions": [
                {
                    "id": "q1",
                    "question_text": "Choose from many options",
                    "question_type": "radio",
                    "ordinal": 1,
                    "required": True,
                    "description": "Select one option",
                    "options": [f"Option {i}" for i in range(100)],  # 100 options
                    "min_value": 1,
                    "max_value": 5
                }
            ]
        }
        
        response = client.post("/api/surveys", json=survey_with_many_options)
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["questions"][0]["options"]) == 100
    
    def test_concurrent_response_submissions(self, client, sample_survey_data):
        """Test submitting multiple responses to the same survey"""
        # Create and publish a survey
        sample_survey_data["is_published"] = True
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Submit many responses
        responses = []
        for i in range(10):
            response_data = {
                "survey_id": survey_id,
                "responses": {"q1": f"Answer {i}", "q2": i + 1, "q3": "Blue"},
                "respondent_name": f"User {i}",
                "respondent_email": f"user{i}@example.com"
            }
            
            response = client.post(f"/api/surveys/{survey_id}/responses", json=response_data)
            assert response.status_code == 200
            responses.append(response.json())
        
        # Verify all responses were created
        response = client.get(f"/api/surveys/{survey_id}/responses")
        assert response.status_code == 200
        all_responses = response.json()
        assert len(all_responses) == 10
        
        # Verify unique IDs
        response_ids = [r["id"] for r in all_responses]
        assert len(set(response_ids)) == 10  # All unique

class TestDatabaseModels:
    """Test the SQLAlchemy database models"""
    
    def test_db_survey_creation(self, db_session):
        """Test creating a DBSurvey in the database"""
        from surveychat_app.models import Survey as DBSurvey
        survey_id = uuid.uuid4()
        survey = DBSurvey(
            id=survey_id,
            title="Database Test Survey",
            description="Testing database operations",
            is_published=False,
            meta_prompt="Test meta prompt",
            status="draft",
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
        retrieved = db_session.query(DBSurvey).filter(DBSurvey.id == survey_id).first()
        
        assert retrieved is not None
        assert retrieved.title == "Database Test Survey"
        assert retrieved.description == "Testing database operations"
        assert retrieved.is_published == False
        assert retrieved.meta_prompt == "Test meta prompt"
        assert retrieved.status == "draft"
        assert retrieved.questions is not None
        assert len(retrieved.questions) == 1
        assert retrieved.questions[0]["question_text"] == "Test question"
    
    def test_db_survey_response_creation(self, db_session):
        """Test creating a SurveyResponse in the database"""
        from surveychat_app.models import Survey as DBSurvey, SurveyResponse as DBSurveyResponse
        # First create a survey
        survey_id = uuid.uuid4()
        survey = DBSurvey(
            id=survey_id,
            title="Survey for Response Test",
            is_published=True,
            meta_prompt="Test meta prompt",
            status="published"
        )
        db_session.add(survey)
        db_session.commit()
        
        # Create a response
        response_id = str(uuid.uuid4())
        response = DBSurveyResponse(
            id=response_id,
            survey_id=survey_id,
            respondent_name="John Doe",
            respondent_email="john@example.com",
            responses={"q1": "Test answer", "q2": 5}
        )
        
        db_session.add(response)
        db_session.commit()
        
        # Retrieve and verify
        retrieved = db_session.query(DBSurveyResponse).filter(DBSurveyResponse.id == response_id).first()
        
        assert retrieved is not None
        assert retrieved.survey_id == survey_id
        assert retrieved.respondent_name == "John Doe"
        assert retrieved.respondent_email == "john@example.com"
        assert retrieved.responses == {"q1": "Test answer", "q2": 5}
        assert retrieved.submitted_at is not None
    
    def test_survey_response_relationship(self, db_session):
        """Test the relationship between Survey and SurveyResponse"""
        from surveychat_app.models import Survey as DBSurvey, SurveyResponse as DBSurveyResponse
        # Create survey
        survey_id = uuid.uuid4()
        survey = DBSurvey(
            id=survey_id,
            title="Relationship Test",
            is_published=True,
            meta_prompt="Test meta prompt",
            status="published"
        )
        db_session.add(survey)
        db_session.commit()
        
        # Create multiple responses
        response1 = DBSurveyResponse(
            survey_id=survey_id,
            respondent_name="User 1",
            responses={"q1": "Answer 1"}
        )
        response2 = DBSurveyResponse(
            survey_id=survey_id,
            respondent_name="User 2",
            responses={"q1": "Answer 2"}
        )
        
        db_session.add_all([response1, response2])
        db_session.commit()
        
        # Test relationship
        retrieved_survey = db_session.query(DBSurvey).filter(DBSurvey.id == survey_id).first()
        
        assert retrieved_survey is not None
        assert len(retrieved_survey.responses) == 2
        assert retrieved_survey.responses[0].respondent_name in ["User 1", "User 2"]
        assert retrieved_survey.responses[1].respondent_name in ["User 1", "User 2"]

class TestModelValidation:
    """Test model validation and edge cases"""
    
    def test_survey_with_empty_values(self):
        """Test Survey model with empty string values"""
        from surveychat_app.models import Survey
        survey = Survey(
            id=str(uuid.uuid4()),
            title="",  # Empty string instead of None
            description=""
        )
        
        # The model should accept empty strings
        assert survey.title == ""
        assert survey.description == ""
    
    def test_question_with_invalid_type(self):
        """Test Question model with edge cases"""
        from surveychat_app.models import Question
        question = Question(
            id=str(uuid.uuid4()),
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
        from surveychat_app.models import Question
        question = Question(
            question_type="radio",
            options=[]  # Empty options for radio question
        )
        
        assert question.options == []
        assert len(question.options) == 0
    
    def test_large_options_list(self):
        """Test Question with many options"""
        from surveychat_app.models import Question
        large_options = [f"Option {i}" for i in range(100)]
        question = Question(
            question_type="checkbox",
            options=large_options
        )
        
        assert len(question.options) == 100
        assert question.options[0] == "Option 0"
        assert question.options[99] == "Option 99" 