import pytest
import requests
import json
from datetime import datetime

BASE_URL = "https://localhost:8000"
TEST_USER_EMAIL = "integration_test_e2e@example.com"
TEST_USER_PASSWORD = "testpassword123"

@pytest.mark.e2e
class TestApiE2E:
    access_token = None
    user_id = None
    survey_id = None

    def test_health_endpoints(self):
        """Test health and readiness endpoints"""
        response = requests.get(f"{BASE_URL}/health/live", verify=False)
        assert response.status_code == 200
        assert response.json().get("status") == "alive"

        response = requests.get(f"{BASE_URL}/health/ready", verify=False)
        assert response.status_code == 200
        assert response.json().get("status") == "ready"

    def test_user_registration(self):
        """Test user registration"""
        response = requests.post(
            f"{BASE_URL}/api/v1/auth/users/",
            json={"email": TEST_USER_EMAIL, "password": TEST_USER_PASSWORD},
            verify=False
        )
        assert response.status_code in [200, 201]
        user_data = response.json()
        TestApiE2E.user_id = user_data.get("id")
        assert TestApiE2E.user_id is not None

    def test_user_login(self):
        """Test user login and token generation"""
        response = requests.post(
            f"{BASE_URL}/api/v1/auth/token",
            data={"username": TEST_USER_EMAIL, "password": TEST_USER_PASSWORD},
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            verify=False
        )
        assert response.status_code == 200
        token_data = response.json()
        TestApiE2E.access_token = token_data.get("access_token")
        assert TestApiE2E.access_token is not None

    def test_survey_creation(self):
        """Test survey creation"""
        assert TestApiE2E.access_token is not None, "No access token available"

        response = requests.post(
            f"{BASE_URL}/api/v1/surveys/meta-prompt",
            json={
                "meta_prompt": "Create a comprehensive customer satisfaction survey"
            },
            headers={"Authorization": f"Bearer {TestApiE2E.access_token}"},
            verify=False
        )
        assert response.status_code == 201
        survey_data = response.json()
        TestApiE2E.survey_id = survey_data.get("id")
        assert TestApiE2E.survey_id is not None

    def test_survey_retrieval(self):
        """Test survey retrieval"""
        assert TestApiE2E.access_token is not None, "No access token available"
        assert TestApiE2E.survey_id is not None, "No survey ID available"

        response = requests.get(
            f"{BASE_URL}/api/v1/surveys/{TestApiE2E.survey_id}",
            headers={"Authorization": f"Bearer {TestApiE2E.access_token}"},
            verify=False
        )
        assert response.status_code == 200
        survey_data = response.json()
        assert survey_data.get("status") is not None

    def test_add_questions(self):
        """Test adding questions to survey"""
        assert TestApiE2E.access_token is not None, "No access token available"
        assert TestApiE2E.survey_id is not None, "No survey ID available"

        questions = [
            {
                "ordinal": 1,
                "question_text": "How satisfied are you with our service?",
                "question_type": "multiple_choice",
            },
            {
                "ordinal": 2,
                "question_text": "What can we improve?",
                "question_type": "text",
            },
        ]

        response = requests.post(
            f"{BASE_URL}/api/v1/surveys/{TestApiE2E.survey_id}/questions",
            json=questions,
            headers={"Authorization": f"Bearer {TestApiE2E.access_token}"},
            verify=False
        )
        assert response.status_code == 200
        survey_data = response.json()
        assert len(survey_data.get("questions", [])) >= 2
    
    def test_authentication_security(self):
        """Test authentication security"""
        response = requests.get(
            f"{BASE_URL}/api/v1/surveys/{TestApiE2E.survey_id if TestApiE2E.survey_id else 'test'}",
            verify=False
        )
        assert response.status_code == 401

    def test_admin_security(self):
        """Test admin endpoint security"""
        assert TestApiE2E.access_token is not None, "No access token available"

        response = requests.get(
            f"{BASE_URL}/api/v1/admin/users/",
            headers={"Authorization": f"Bearer {TestApiE2E.access_token}"},
            verify=False
        )
        assert response.status_code == 403 