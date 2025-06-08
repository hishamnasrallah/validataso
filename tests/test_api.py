import pytest
from fastapi.testclient import TestClient
from typing import Dict, Any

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
        survey_data["id"] = "test-survey-123"
        
        response = client.post("/api/surveys", json=survey_data)
        
        # Debug output
        if response.status_code != 200:
            print(f"Response status: {response.status_code}")
            print(f"Response content: {response.content}")
            print(f"Response text: {response.text}")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == "test-survey-123"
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