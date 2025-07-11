"""Unit tests for analytics API endpoints."""

import pytest
import uuid
from datetime import datetime, timezone
from unittest.mock import Mock, patch
from fastapi.testclient import TestClient
from fastapi import HTTPException

from Validata_app.api.endpoints.analytics import router
from Validata_app.models.user import User
from Validata_app.models.survey import Survey, StatusEnum
from Validata_app.models.survey_response import SurveyResponse


class TestAnalyticsAPI:
    """Test analytics API endpoints."""

    @pytest.fixture
    def client(self):
        """Create test client."""
        from fastapi import FastAPI

        app = FastAPI()
        app.include_router(router)
        return TestClient(app)

    @pytest.fixture
    def test_user(self):
        """Create a test user."""
        return User(
            id=uuid.uuid4(),
            email="test@example.com",
            hashed_password="hashed_password",
            role="user",
        )

    @pytest.fixture
    def test_survey(self, test_user):
        """Create a test survey."""
        return Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Test Survey",
            description="Test description",
            status=StatusEnum.active,
            questions=[
                {
                    "id": "q1",
                    "question_text": "What is your favorite color?",
                    "question_type": "multiple_choice",
                    "options": ["Red", "Blue", "Green"],
                    "required": True,
                }
            ],
            created_at=datetime.now(timezone.utc),
        )

    @pytest.fixture
    def mock_db(self):
        """Create a mock database session."""
        return Mock()

    @pytest.fixture
    def mock_analytics_service(self):
        """Mock analytics service."""
        with patch("Validata_app.api.endpoints.analytics.analytics_service") as mock:
            yield mock

    def test_get_survey_analytics_overview_success(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test successful analytics overview endpoint."""
        # Setup mocks
        mock_analytics_service.get_survey_analytics_overview.return_value = {
            "survey_id": str(test_survey.id),
            "survey_title": "Test Survey",
            "total_responses": 10,
            "total_questions": 2,
            "completion_rate": 85.5,
            "recent_responses": 5,
            "avg_responses_per_day": 2.5,
            "survey_status": "active",
            "created_at": "2024-01-01T00:00:00Z",
            "last_response_at": "2024-01-15T12:00:00Z",
        }

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/overview")

            assert response.status_code == 200
            data = response.json()
            assert data["survey_id"] == str(test_survey.id)
            assert data["survey_title"] == "Test Survey"
            assert data["total_responses"] == 10
            assert data["completion_rate"] == 85.5

    def test_get_survey_analytics_overview_not_found(
        self, client, test_user, mock_db, mock_analytics_service
    ):
        """Test analytics overview when survey not found."""
        # Setup mocks
        mock_analytics_service.get_survey_analytics_overview.return_value = {}

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{uuid.uuid4()}/analytics/overview")

            assert response.status_code == 404
            assert "Survey not found or access denied" in response.json()["detail"]

    def test_get_response_trends_success(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test successful response trends endpoint."""
        # Setup mocks
        mock_analytics_service.get_response_trends.return_value = [
            {"date": "2024-01-01", "responses": 5, "cumulative": 5},
            {"date": "2024-01-02", "responses": 3, "cumulative": 8},
            {"date": "2024-01-03", "responses": 7, "cumulative": 15},
        ]

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/trends?days=7")

            assert response.status_code == 200
            data = response.json()
            assert len(data) == 3
            assert data[0]["date"] == "2024-01-01"
            assert data[0]["responses"] == 5
            assert data[0]["cumulative"] == 5

    def test_get_response_trends_no_data(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test response trends when no data available."""
        # Setup mocks
        mock_analytics_service.get_response_trends.return_value = []

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/trends?days=7")

            assert response.status_code == 200
            data = response.json()
            assert data == []

    def test_get_question_analytics_success(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test successful question analytics endpoint."""
        # Setup mocks
        mock_analytics_service.get_question_analytics.return_value = {
            "total_responses": 10,
            "questions": {
                "q1": {
                    "question_text": "What is your favorite color?",
                    "question_type": "multiple_choice",
                    "stats": {
                        "response_count": 10,
                        "response_rate": 100.0,
                        "answer_distribution": {"Red": 5, "Blue": 3, "Green": 2},
                        "total_answers": 10,
                        "most_common_answer": "Red",
                        "answer_options": ["Red", "Blue", "Green"],
                    },
                }
            },
        }

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/questions")

            assert response.status_code == 200
            data = response.json()
            assert data["total_responses"] == 10
            assert "q1" in data["questions"]
            assert data["questions"]["q1"]["question_text"] == "What is your favorite color?"
            assert data["questions"]["q1"]["stats"]["response_count"] == 10

    def test_get_question_analytics_no_data(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test question analytics when no data available."""
        # Setup mocks
        mock_analytics_service.get_question_analytics.return_value = {}

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/questions")

            assert response.status_code == 200
            data = response.json()
            assert data["total_responses"] == 0
            assert data["questions"] == {}

    def test_get_demographic_analytics_success(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test successful demographic analytics endpoint."""
        # Setup mocks
        mock_analytics_service.get_demographic_analytics.return_value = {
            "total_responses": 10,
            "respondents_with_names": 8,
            "respondents_with_emails": 7,
            "unique_ip_addresses": 9,
            "device_types": {"desktop": 6, "mobile": 3, "tablet": 1, "unknown": 0},
            "completion_times": [120, 180, 90],
            "response_rate_by_day": {"Monday": 3, "Tuesday": 2, "Wednesday": 5},
            "geographic_distribution": {"unique_locations": 5},
        }

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/demographics")

            assert response.status_code == 200
            data = response.json()
            assert data["total_responses"] == 10
            assert data["respondents_with_names"] == 8
            assert data["respondents_with_emails"] == 7
            assert data["unique_ip_addresses"] == 9
            assert data["device_types"]["desktop"] == 6
            assert data["device_types"]["mobile"] == 3

    def test_get_user_surveys_analytics_success(
        self, client, test_user, mock_db, mock_analytics_service
    ):
        """Test successful user surveys analytics endpoint."""
        # Setup mocks
        mock_analytics_service.get_user_surveys_analytics.return_value = {
            "total_surveys": 3,
            "total_responses": 25,
            "active_surveys": 2,
            "published_surveys": 1,
            "average_responses_per_survey": 8.33,
            "surveys": [
                {
                    "survey_id": str(uuid.uuid4()),
                    "title": "Survey 1",
                    "status": "active",
                    "is_published": True,
                    "total_responses": 15,
                    "recent_responses": 5,
                    "created_at": "2024-01-01T00:00:00Z",
                    "updated_at": "2024-01-15T12:00:00Z",
                }
            ],
        }

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get("/analytics/user/surveys")

            assert response.status_code == 200
            data = response.json()
            assert data["total_surveys"] == 3
            assert data["total_responses"] == 25
            assert data["active_surveys"] == 2
            assert data["published_surveys"] == 1
            assert data["average_responses_per_survey"] == 8.33
            assert len(data["surveys"]) == 1

    def test_export_survey_analytics_success(self, client, test_user, test_survey, mock_db):
        """Test successful analytics export endpoint."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            export_request = {
                "survey_id": str(test_survey.id),
                "export_type": "overview",
                "format": "json",
            }

            response = client.post(
                f"/surveys/{test_survey.id}/analytics/export", json=export_request
            )

            assert response.status_code == 202
            data = response.json()
            assert "export_id" in data
            assert data["survey_id"] == str(test_survey.id)
            assert data["export_type"] == "overview"
            assert data["format"] == "json"
            assert data["status"] == "processing"

    def test_export_survey_analytics_survey_not_found(self, client, test_user, mock_db):
        """Test analytics export when survey not found."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = None

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            export_request = {
                "survey_id": str(uuid.uuid4()),
                "export_type": "overview",
                "format": "json",
            }

            response = client.post(f"/surveys/{uuid.uuid4()}/analytics/export", json=export_request)

            assert response.status_code == 404
            assert "Survey not found or access denied" in response.json()["detail"]

    def test_get_export_status_success(self, client, test_user, mock_db):
        """Test successful export status endpoint."""
        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            export_id = str(uuid.uuid4())
            response = client.get(f"/analytics/export/{export_id}/status")

            assert response.status_code == 200
            data = response.json()
            assert data["export_id"] == export_id
            assert data["status"] == "completed"
            assert "download_url" in data

    def test_download_export_not_implemented(self, client, test_user, mock_db):
        """Test download export endpoint (not implemented)."""
        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            export_id = str(uuid.uuid4())
            response = client.get(f"/analytics/export/{export_id}/download")

            assert response.status_code == 501
            assert "Export download not yet implemented" in response.json()["detail"]

    def test_analytics_endpoints_require_authentication(self, client, test_survey):
        """Test that analytics endpoints require authentication."""
        # Test without authentication
        response = client.get(f"/surveys/{test_survey.id}/analytics/overview")
        assert response.status_code == 422  # FastAPI validation error for missing dependency

        response = client.get(f"/surveys/{test_survey.id}/analytics/trends")
        assert response.status_code == 422

        response = client.get(f"/surveys/{test_survey.id}/analytics/questions")
        assert response.status_code == 422

        response = client.get(f"/surveys/{test_survey.id}/analytics/demographics")
        assert response.status_code == 422

        response = client.get("/analytics/user/surveys")
        assert response.status_code == 422

    def test_response_trends_parameter_validation(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test response trends parameter validation."""
        # Setup mocks
        mock_analytics_service.get_response_trends.return_value = []

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            # Test invalid days parameter (too small)
            response = client.get(f"/surveys/{test_survey.id}/analytics/trends?days=0")
            assert response.status_code == 422

            # Test invalid days parameter (too large)
            response = client.get(f"/surveys/{test_survey.id}/analytics/trends?days=400")
            assert response.status_code == 422

            # Test valid days parameter
            response = client.get(f"/surveys/{test_survey.id}/analytics/trends?days=30")
            assert response.status_code == 200

    def test_analytics_service_error_handling(
        self, client, test_user, test_survey, mock_db, mock_analytics_service
    ):
        """Test error handling when analytics service fails."""
        # Setup mocks to raise exception
        mock_analytics_service.get_survey_analytics_overview.side_effect = Exception(
            "Service error"
        )

        with (
            patch("Validata_app.api.endpoints.analytics.get_db", return_value=mock_db),
            patch("Validata_app.api.endpoints.analytics.get_current_user", return_value=test_user),
        ):

            response = client.get(f"/surveys/{test_survey.id}/analytics/overview")

            assert response.status_code == 500
            assert "Internal server error" in response.json()["detail"]
