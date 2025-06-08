import pytest
import json
from fastapi.testclient import TestClient
from surveychat_app.models import DBSurvey, SurveyResponse
import uuid

class TestSurveyAPI:
    """Test the survey API endpoints"""
    
    def test_create_survey(self, client, sample_survey_data):
        """Test creating a new survey"""
        response = client.post("/api/surveys", json=sample_survey_data)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["title"] == sample_survey_data["title"]
        assert data["description"] == sample_survey_data["description"]
        assert data["welcome_title"] == sample_survey_data["welcome_title"]
        assert data["is_published"] == sample_survey_data["is_published"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
        assert len(data["questions"]) == len(sample_survey_data["questions"])
    
    def test_create_survey_with_id(self, client, sample_survey_data):
        """Test creating a survey with specific ID"""
        survey_id = str(uuid.uuid4())
        sample_survey_data["id"] = survey_id
        
        response = client.post("/api/surveys", json=sample_survey_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == survey_id
    
    def test_update_existing_survey(self, client, sample_survey_data):
        """Test updating an existing survey"""
        # First create a survey
        response = client.post("/api/surveys", json=sample_survey_data)
        assert response.status_code == 200
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Update the survey
        updated_data = sample_survey_data.copy()
        updated_data["id"] = survey_id
        updated_data["title"] = "Updated Test Survey"
        updated_data["is_published"] = True
        
        response = client.post("/api/surveys", json=updated_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == survey_id
        assert data["title"] == "Updated Test Survey"
        assert data["is_published"] == True
    
    def test_get_all_surveys(self, client, sample_survey_data):
        """Test retrieving all surveys"""
        # Create a few surveys first
        for i in range(3):
            survey_data = sample_survey_data.copy()
            survey_data["title"] = f"Test Survey {i}"
            client.post("/api/surveys", json=survey_data)
        
        response = client.get("/api/surveys")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 3
        
        # Verify survey structure
        for survey in data:
            assert "id" in survey
            assert "title" in survey
            assert "description" in survey
            assert "is_published" in survey
            assert "created_at" in survey
            assert "response_count" in survey
    
    def test_get_survey_by_id(self, client, sample_survey_data):
        """Test retrieving a specific survey by ID"""
        # Create a survey first
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Retrieve the survey
        response = client.get(f"/api/surveys/{survey_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == survey_id
        assert data["title"] == sample_survey_data["title"]
        assert data["description"] == sample_survey_data["description"]
        assert len(data["questions"]) == len(sample_survey_data["questions"])
    
    def test_get_nonexistent_survey(self, client):
        """Test retrieving a survey that doesn't exist"""
        nonexistent_id = str(uuid.uuid4())
        response = client.get(f"/api/surveys/{nonexistent_id}")
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_delete_survey(self, client, sample_survey_data):
        """Test deleting a survey"""
        # Create a survey first
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Delete the survey
        response = client.delete(f"/api/surveys/{survey_id}")
        
        assert response.status_code == 200
        assert "deleted successfully" in response.json()["message"]
        
        # Verify it's deleted
        response = client.get(f"/api/surveys/{survey_id}")
        assert response.status_code == 404

class TestSurveyResponseAPI:
    """Test the survey response API endpoints"""
    
    def test_submit_response(self, client, sample_survey_data, sample_response_data):
        """Test submitting a response to a survey"""
        # Create and publish a survey first
        sample_survey_data["is_published"] = True
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Submit a response
        response_data = sample_response_data.copy()
        response_data["survey_id"] = survey_id
        
        response = client.post(f"/api/surveys/{survey_id}/responses", json=response_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["survey_id"] == survey_id
        assert data["respondent_name"] == response_data["respondent_name"]
        assert data["respondent_email"] == response_data["respondent_email"]
        assert data["responses"] == response_data["responses"]
        assert "id" in data
        assert "submitted_at" in data
    
    def test_submit_response_to_unpublished_survey(self, client, sample_survey_data, sample_response_data):
        """Test submitting a response to an unpublished survey"""
        # Create an unpublished survey
        sample_survey_data["is_published"] = False
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Try to submit a response
        response_data = sample_response_data.copy()
        response_data["survey_id"] = survey_id
        
        response = client.post(f"/api/surveys/{survey_id}/responses", json=response_data)
        
        assert response.status_code == 400
        assert "not published" in response.json()["detail"].lower()
    
    def test_submit_response_to_nonexistent_survey(self, client, sample_response_data):
        """Test submitting a response to a survey that doesn't exist"""
        nonexistent_id = str(uuid.uuid4())
        response_data = sample_response_data.copy()
        response_data["survey_id"] = nonexistent_id
        
        response = client.post(f"/api/surveys/{nonexistent_id}/responses", json=response_data)
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_get_survey_responses(self, client, sample_survey_data, sample_response_data):
        """Test retrieving all responses for a survey"""
        # Create and publish a survey
        sample_survey_data["is_published"] = True
        response = client.post("/api/surveys", json=sample_survey_data)
        created_survey = response.json()
        survey_id = created_survey["id"]
        
        # Submit multiple responses
        for i in range(3):
            response_data = sample_response_data.copy()
            response_data["survey_id"] = survey_id
            response_data["respondent_name"] = f"User {i}"
            response_data["respondent_email"] = f"user{i}@example.com"
            
            client.post(f"/api/surveys/{survey_id}/responses", json=response_data)
        
        # Get all responses
        response = client.get(f"/api/surveys/{survey_id}/responses")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 3
        
        # Verify response structure
        for response_item in data:
            assert "id" in response_item
            assert "survey_id" in response_item
            assert "submitted_at" in response_item
            assert "respondent_name" in response_item
            assert "responses" in response_item
            assert response_item["survey_id"] == survey_id
    
    def test_get_responses_for_nonexistent_survey(self, client):
        """Test getting responses for a survey that doesn't exist"""
        nonexistent_id = str(uuid.uuid4())
        response = client.get(f"/api/surveys/{nonexistent_id}/responses")
        
        assert response.status_code == 404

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