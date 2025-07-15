import pytest
import httpx
import json
from typing import Dict, Any

BASE_URL = "https://localhost:8000"

@pytest.fixture
async def auth_token():
    """Get authentication token for testing"""
    async with httpx.AsyncClient(verify=False) as client:
        # Register test user
        await client.post(f"{BASE_URL}/api/v1/auth/register", json={
            "email": "survey_test@example.com",
            "password": "testpass123"
        })
        
        # Login to get token
        response = await client.post(f"{BASE_URL}/api/v1/auth/token", data={
            "username": "survey_test@example.com",
            "password": "testpass123"
        })
        return response.json()["access_token"]

@pytest.mark.e2e
async def test_survey_creation_flow(auth_token):
    """Test complete survey creation workflow"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create survey with multiple question types
        survey_data = {
            "title": "Customer Satisfaction Survey",
            "description": "Comprehensive feedback collection",
            "questions": [
                {
                    "text": "How satisfied are you with our service?",
                    "type": "multiple_choice",
                    "options": ["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very Dissatisfied"],
                    "required": True
                },
                {
                    "text": "What improvements would you suggest?",
                    "type": "text",
                    "required": False
                },
                {
                    "text": "Rate our product quality (1-10)",
                    "type": "rating",
                    "min_value": 1,
                    "max_value": 10,
                    "required": True
                }
            ]
        }
        
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json=survey_data, headers=headers)
        assert response.status_code == 201
        survey = response.json()
        
        # Verify survey structure
        assert survey["title"] == survey_data["title"]
        assert survey["description"] == survey_data["description"]
        assert len(survey["questions"]) == 3
        assert survey["status"] == "draft"
        
        return survey["id"]

@pytest.mark.e2e
async def test_survey_validation_errors(auth_token):
    """Test survey creation validation"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Test empty title
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json={
            "title": "",
            "description": "Test survey"
        }, headers=headers)
        assert response.status_code == 422
        
        # Test missing required fields
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json={
            "description": "Test survey"
        }, headers=headers)
        assert response.status_code == 422
        
        # Test invalid question type
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json={
            "title": "Test Survey",
            "questions": [{"text": "Test?", "type": "invalid_type"}]
        }, headers=headers)
        assert response.status_code == 422

@pytest.mark.e2e
async def test_survey_lifecycle_management(auth_token):
    """Test survey status transitions and lifecycle"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create survey
        survey_data = {
            "title": "Lifecycle Test Survey",
            "description": "Testing survey lifecycle",
            "questions": [{"text": "Test question?", "type": "text"}]
        }
        
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json=survey_data, headers=headers)
        survey_id = response.json()["id"]
        
        # Publish survey
        response = await client.patch(f"{BASE_URL}/api/v1/surveys/{survey_id}/publish", headers=headers)
        assert response.status_code == 200
        assert response.json()["status"] == "published"
        
        # Try to edit published survey (should fail)
        response = await client.put(f"{BASE_URL}/api/v1/surveys/{survey_id}", json={
            "title": "Modified Title"
        }, headers=headers)
        assert response.status_code == 400
        
        # Close survey
        response = await client.patch(f"{BASE_URL}/api/v1/surveys/{survey_id}/close", headers=headers)
        assert response.status_code == 200
        assert response.json()["status"] == "closed"

@pytest.mark.e2e
async def test_survey_response_collection(auth_token):
    """Test survey response submission and retrieval"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create and publish survey
        survey_data = {
            "title": "Response Test Survey",
            "questions": [
                {"text": "Your name?", "type": "text", "required": True},
                {"text": "Rating (1-5)?", "type": "rating", "min_value": 1, "max_value": 5}
            ]
        }
        
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json=survey_data, headers=headers)
        survey_id = response.json()["id"]
        
        await client.patch(f"{BASE_URL}/api/v1/surveys/{survey_id}/publish", headers=headers)
        
        # Submit multiple responses
        responses_data = [
            {"answers": [{"question_id": 1, "value": "John Doe"}, {"question_id": 2, "value": "4"}]},
            {"answers": [{"question_id": 1, "value": "Jane Smith"}, {"question_id": 2, "value": "5"}]},
            {"answers": [{"question_id": 1, "value": "Bob Wilson"}, {"question_id": 2, "value": "3"}]}
        ]
        
        for response_data in responses_data:
            response = await client.post(f"{BASE_URL}/api/v1/surveys/{survey_id}/responses", 
                                       json=response_data)
            assert response.status_code == 201
        
        # Get survey analytics
        response = await client.get(f"{BASE_URL}/api/v1/surveys/{survey_id}/analytics", headers=headers)
        assert response.status_code == 200
        analytics = response.json()
        assert analytics["total_responses"] == 3
        assert "response_rate" in analytics
        assert "completion_rate" in analytics

@pytest.mark.e2e
async def test_survey_search_and_filtering():
    """Test survey search and filtering capabilities"""
    async with httpx.AsyncClient(verify=False) as client:
        # Test public survey listing
        response = await client.get(f"{BASE_URL}/api/v1/surveys/public")
        assert response.status_code == 200
        surveys = response.json()
        assert isinstance(surveys, list)
        
        # Test search functionality
        response = await client.get(f"{BASE_URL}/api/v1/surveys/public?search=customer")
        assert response.status_code == 200
        
        # Test filtering by category
        response = await client.get(f"{BASE_URL}/api/v1/surveys/public?category=feedback")
        assert response.status_code == 200

@pytest.mark.e2e
async def test_survey_permissions_and_access_control(auth_token):
    """Test survey access control and permissions"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create private survey
        survey_data = {
            "title": "Private Survey",
            "description": "Access controlled survey",
            "is_public": False,
            "questions": [{"text": "Private question?", "type": "text"}]
        }
        
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json=survey_data, headers=headers)
        survey_id = response.json()["id"]
        
        # Try to access without authentication
        response = await client.get(f"{BASE_URL}/api/v1/surveys/{survey_id}")
        assert response.status_code == 401
        
        # Access with proper authentication
        response = await client.get(f"{BASE_URL}/api/v1/surveys/{survey_id}", headers=headers)
        assert response.status_code == 200

@pytest.mark.e2e
async def test_survey_bulk_operations(auth_token):
    """Test bulk operations on surveys"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create multiple surveys
        survey_ids = []
        for i in range(3):
            survey_data = {
                "title": f"Bulk Test Survey {i+1}",
                "questions": [{"text": f"Question {i+1}?", "type": "text"}]
            }
            response = await client.post(f"{BASE_URL}/api/v1/surveys", json=survey_data, headers=headers)
            survey_ids.append(response.json()["id"])
        
        # Bulk publish
        response = await client.post(f"{BASE_URL}/api/v1/surveys/bulk/publish", 
                                   json={"survey_ids": survey_ids}, headers=headers)
        assert response.status_code == 200
        
        # Bulk delete
        response = await client.post(f"{BASE_URL}/api/v1/surveys/bulk/delete", 
                                   json={"survey_ids": survey_ids[:2]}, headers=headers)
        assert response.status_code == 200

@pytest.mark.e2e
async def test_survey_export_and_import(auth_token):
    """Test survey export and import functionality"""
    async with httpx.AsyncClient(verify=False) as client:
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create survey with responses
        survey_data = {
            "title": "Export Test Survey",
            "questions": [{"text": "Export question?", "type": "text"}]
        }
        
        response = await client.post(f"{BASE_URL}/api/v1/surveys", json=survey_data, headers=headers)
        survey_id = response.json()["id"]
        
        # Export survey data
        response = await client.get(f"{BASE_URL}/api/v1/surveys/{survey_id}/export", headers=headers)
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
        
        # Export as CSV
        response = await client.get(f"{BASE_URL}/api/v1/surveys/{survey_id}/export?format=csv", headers=headers)
        assert response.status_code == 200
        assert "text/csv" in response.headers["content-type"] 