"""Unit tests for analytics service."""

import pytest
import uuid
from datetime import datetime, timedelta, timezone
from unittest.mock import Mock, patch
from sqlalchemy.orm import Session

from Validata_app.services.analytics_service import (
    get_survey_analytics_overview,
    get_response_trends,
    get_question_analytics,
    get_demographic_analytics,
    get_user_surveys_analytics,
    _calculate_daily_response_rate,
    _analyze_geographic_distribution,
)
from Validata_app.models.survey import Survey, StatusEnum
from Validata_app.models.survey_response import SurveyResponse
from Validata_app.models.user import User


class TestAnalyticsService:
    """Test analytics service functionality."""

    @pytest.fixture
    def mock_db(self):
        """Create a mock database session."""
        return Mock(spec=Session)

    @pytest.fixture
    def test_user(self):
        """Create a test user."""
        user = User(
            id=uuid.uuid4(),
            email="test@example.com",
            hashed_password="hashed_password",
            role="user",
        )
        return user

    @pytest.fixture
    def test_survey(self, test_user):
        """Create a test survey."""
        survey = Survey(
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
                },
                {
                    "id": "q2",
                    "question_text": "Rate your satisfaction (1-5)",
                    "question_type": "rating",
                    "min_value": 1,
                    "max_value": 5,
                    "required": True,
                },
            ],
            created_at=datetime.now(timezone.utc) - timedelta(days=10),
        )
        return survey

    @pytest.fixture
    def test_responses(self, test_survey):
        """Create test responses."""
        responses = [
            SurveyResponse(
                id=uuid.uuid4(),
                survey_id=test_survey.id,
                responses={"q1": "Red", "q2": "4"},
                respondent_name="John Doe",
                respondent_email="john@example.com",
                ip_address="192.168.1.1",
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                submitted_at=datetime.now(timezone.utc) - timedelta(days=1),
            ),
            SurveyResponse(
                id=uuid.uuid4(),
                survey_id=test_survey.id,
                responses={"q1": "Blue", "q2": "5"},
                respondent_name="Jane Smith",
                respondent_email="jane@example.com",
                ip_address="192.168.1.2",
                user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 14_0)",
                submitted_at=datetime.now(timezone.utc) - timedelta(hours=12),
            ),
        ]
        return responses

    def test_get_survey_analytics_overview_success(
        self, mock_db, test_user, test_survey, test_responses
    ):
        """Test successful analytics overview retrieval."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = test_responses

        # Call function
        result = get_survey_analytics_overview(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result is not None
        assert result["survey_id"] == str(test_survey.id)
        assert result["survey_title"] == "Test Survey"
        assert result["total_responses"] == 2
        assert result["total_questions"] == 2
        assert result["completion_rate"] == 100.0
        assert result["recent_responses"] == 2
        assert result["survey_status"] == "active"

    def test_get_survey_analytics_overview_survey_not_found(self, mock_db, test_user):
        """Test analytics overview when survey not found."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = None

        # Call function
        result = get_survey_analytics_overview(
            db=mock_db, survey_id=str(uuid.uuid4()), user_id=str(test_user.id)
        )

        # Verify result
        assert result == {}

    def test_get_survey_analytics_overview_wrong_owner(self, mock_db, test_user, test_survey):
        """Test analytics overview when user doesn't own survey."""
        # Setup mocks - survey exists but belongs to different user
        test_survey.user_id = uuid.uuid4()  # Different user
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey

        # Call function
        result = get_survey_analytics_overview(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result == {}

    def test_get_response_trends_success(self, mock_db, test_user, test_survey, test_responses):
        """Test successful response trends retrieval."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = test_responses

        # Call function
        result = get_response_trends(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id), days=7
        )

        # Verify result
        assert result is not None
        assert len(result) == 7  # 7 days of data
        assert all("date" in trend for trend in result)
        assert all("responses" in trend for trend in result)
        assert all("cumulative" in trend for trend in result)

    def test_get_response_trends_no_data(self, mock_db, test_user, test_survey):
        """Test response trends when no responses exist."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = []

        # Call function
        result = get_response_trends(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id), days=7
        )

        # Verify result
        assert result is not None
        assert len(result) == 7
        assert all(trend["responses"] == 0 for trend in result)

    def test_get_question_analytics_success(self, mock_db, test_user, test_survey, test_responses):
        """Test successful question analytics retrieval."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = test_responses

        # Call function
        result = get_question_analytics(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result is not None
        assert result["total_responses"] == 2
        assert "questions" in result
        assert len(result["questions"]) == 2

        # Check question 1 (multiple choice)
        q1_analytics = result["questions"]["q1"]
        assert q1_analytics["question_text"] == "What is your favorite color?"
        assert q1_analytics["question_type"] == "multiple_choice"
        assert q1_analytics["stats"]["response_count"] == 2
        assert q1_analytics["stats"]["response_rate"] == 100.0
        assert "Red" in q1_analytics["stats"]["answer_distribution"]
        assert "Blue" in q1_analytics["stats"]["answer_distribution"]

        # Check question 2 (rating)
        q2_analytics = result["questions"]["q2"]
        assert q2_analytics["question_text"] == "Rate your satisfaction (1-5)"
        assert q2_analytics["question_type"] == "rating"
        assert q2_analytics["stats"]["response_count"] == 2
        assert q2_analytics["stats"]["average_rating"] == 4.5
        assert q2_analytics["stats"]["min_rating"] == 4.0
        assert q2_analytics["stats"]["max_rating"] == 5.0

    def test_get_question_analytics_no_responses(self, mock_db, test_user, test_survey):
        """Test question analytics when no responses exist."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = []

        # Call function
        result = get_question_analytics(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result is not None
        assert result["total_responses"] == 0
        assert result["questions"] == {}

    def test_get_demographic_analytics_success(
        self, mock_db, test_user, test_survey, test_responses
    ):
        """Test successful demographic analytics retrieval."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = test_responses

        # Call function
        result = get_demographic_analytics(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result is not None
        assert result["total_responses"] == 2
        assert result["respondents_with_names"] == 2
        assert result["respondents_with_emails"] == 2
        assert result["unique_ip_addresses"] == 2
        assert "device_types" in result
        assert result["device_types"]["desktop"] == 1
        assert result["device_types"]["mobile"] == 1
        assert "response_rate_by_day" in result
        assert "geographic_distribution" in result

    def test_get_demographic_analytics_no_responses(self, mock_db, test_user, test_survey):
        """Test demographic analytics when no responses exist."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = []

        # Call function
        result = get_demographic_analytics(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result is not None
        assert result["total_responses"] == 0
        assert result["respondents_with_names"] == 0
        assert result["respondents_with_emails"] == 0
        assert result["unique_ip_addresses"] == 0

    def test_get_user_surveys_analytics_success(
        self, mock_db, test_user, test_survey, test_responses
    ):
        """Test successful user surveys analytics retrieval."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.all.return_value = [test_survey]
        mock_db.query.return_value.filter.return_value.count.return_value = 2

        # Call function
        result = get_user_surveys_analytics(db=mock_db, user_id=str(test_user.id))

        # Verify result
        assert result is not None
        assert result["total_surveys"] == 1
        assert result["total_responses"] == 2
        assert result["active_surveys"] == 1
        assert result["published_surveys"] == 0
        assert result["average_responses_per_survey"] == 2.0
        assert len(result["surveys"]) == 1

        # Check survey data
        survey_data = result["surveys"][0]
        assert survey_data["survey_id"] == str(test_survey.id)
        assert survey_data["title"] == "Test Survey"
        assert survey_data["status"] == "active"
        assert survey_data["total_responses"] == 2

    def test_get_user_surveys_analytics_no_surveys(self, mock_db, test_user):
        """Test user surveys analytics when no surveys exist."""
        # Setup mocks
        mock_db.query.return_value.filter.return_value.all.return_value = []

        # Call function
        result = get_user_surveys_analytics(db=mock_db, user_id=str(test_user.id))

        # Verify result
        assert result is not None
        assert result["total_surveys"] == 0
        assert result["total_responses"] == 0
        assert result["active_surveys"] == 0
        assert result["published_surveys"] == 0
        assert result["average_responses_per_survey"] == 0.0
        assert len(result["surveys"]) == 0

    def test_calculate_daily_response_rate(self, test_responses):
        """Test daily response rate calculation."""
        result = _calculate_daily_response_rate(test_responses)

        assert isinstance(result, dict)
        assert len(result) > 0
        # Should have entries for the days when responses were submitted
        assert all(isinstance(day, str) for day in result.keys())
        assert all(isinstance(count, int) for count in result.values())

    def test_analyze_geographic_distribution(self):
        """Test geographic distribution analysis."""
        ip_addresses = ["192.168.1.1", "192.168.1.2", "10.0.0.1"]
        result = _analyze_geographic_distribution(ip_addresses)

        assert isinstance(result, dict)
        assert "unique_locations" in result
        assert result["unique_locations"] == 3

    def test_analytics_service_error_handling(self, mock_db, test_user):
        """Test error handling in analytics service."""
        # Setup mock to raise exception
        mock_db.query.side_effect = Exception("Database error")

        # Test that functions handle errors gracefully
        result = get_survey_analytics_overview(
            db=mock_db, survey_id=str(uuid.uuid4()), user_id=str(test_user.id)
        )

        assert result == {}

    def test_question_analytics_with_different_types(self, mock_db, test_user, test_survey):
        """Test question analytics with different question types."""
        # Create survey with various question types
        test_survey.questions = [
            {
                "id": "q1",
                "question_text": "Multiple choice question",
                "question_type": "multiple_choice",
                "options": ["A", "B", "C"],
                "required": True,
            },
            {
                "id": "q2",
                "question_text": "Rating question",
                "question_type": "rating",
                "min_value": 1,
                "max_value": 5,
                "required": True,
            },
            {
                "id": "q3",
                "question_text": "Number question",
                "question_type": "number",
                "required": True,
            },
            {
                "id": "q4",
                "question_text": "Text question",
                "question_type": "text",
                "required": True,
            },
        ]

        # Create responses with different answer types
        responses = [
            SurveyResponse(
                id=uuid.uuid4(),
                survey_id=test_survey.id,
                responses={
                    "q1": ["A", "B"],  # Multiple choice with multiple selections
                    "q2": "4",  # Rating
                    "q3": "42",  # Number
                    "q4": "Free text answer",  # Text
                },
                submitted_at=datetime.now(timezone.utc),
            )
        ]

        # Setup mocks
        mock_db.query.return_value.filter.return_value.first.return_value = test_survey
        mock_db.query.return_value.filter.return_value.all.return_value = responses

        # Call function
        result = get_question_analytics(
            db=mock_db, survey_id=str(test_survey.id), user_id=str(test_user.id)
        )

        # Verify result
        assert result is not None
        assert result["total_responses"] == 1
        assert len(result["questions"]) == 4

        # Check multiple choice analytics
        q1_analytics = result["questions"]["q1"]
        assert q1_analytics["stats"]["most_common_answer"] == "A"
        assert len(q1_analytics["stats"]["answer_options"]) == 3

        # Check rating analytics
        q2_analytics = result["questions"]["q2"]
        assert q2_analytics["stats"]["average_rating"] == 4.0
        assert q2_analytics["stats"]["min_rating"] == 4.0
        assert q2_analytics["stats"]["max_rating"] == 4.0

        # Check number analytics
        q3_analytics = result["questions"]["q3"]
        assert q3_analytics["stats"]["average_value"] == 42.0
        assert q3_analytics["stats"]["min_value"] == 42.0
        assert q3_analytics["stats"]["max_value"] == 42.0
