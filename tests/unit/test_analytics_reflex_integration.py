"""Test analytics Reflex integration."""

import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime, timezone

from Validata_app.state.analytics_state import AnalyticsState


class TestAnalyticsState:
    """Test the AnalyticsState class."""

    def test_analytics_state_initialization(self):
        """Test that AnalyticsState initializes correctly."""
        state = AnalyticsState()

        # Check that all state variables are initialized
        assert state.survey_analytics == {}
        assert state.response_trends == []
        assert state.question_analytics == {}
        assert state.demographic_analytics == {}
        assert state.user_surveys_analytics == {}
        assert state.selected_survey_for_analytics == ""
        assert state.analytics_loading is False
        assert state.analytics_error == ""
        assert state.export_jobs == []
        assert state.current_export_id == ""
        assert state.export_loading is False
        assert state.date_range_start == ""
        assert state.date_range_end == ""
        assert state.selected_export_type == "overview"
        assert state.selected_export_format == "json"

    def test_load_survey_analytics(self):
        """Test loading survey analytics."""
        state = AnalyticsState()

        # Mock the time.sleep to avoid actual delay
        with patch("time.sleep"):
            state.load_survey_analytics("test-survey-id")

        # Check that analytics were loaded
        assert state.selected_survey_for_analytics == "test-survey-id"
        assert state.analytics_loading is False
        assert state.analytics_error == ""
        assert state.survey_analytics["survey_id"] == "test-survey-id"
        assert state.survey_analytics["total_responses"] == 150
        assert state.survey_analytics["completion_rate"] == 85.5

    def test_load_response_trends(self):
        """Test loading response trends."""
        state = AnalyticsState()

        state.load_response_trends("test-survey-id", 30)

        # Check that trends were loaded
        assert state.analytics_loading is False
        assert state.analytics_error == ""
        assert len(state.response_trends) == 3
        assert state.response_trends[0]["date"] == "2024-01-01"
        assert state.response_trends[0]["responses"] == 5

    def test_load_question_analytics(self):
        """Test loading question analytics."""
        state = AnalyticsState()

        state.load_question_analytics("test-survey-id")

        # Check that question analytics were loaded
        assert state.analytics_loading is False
        assert state.analytics_error == ""
        assert state.question_analytics["total_responses"] == 150
        assert "q1" in state.question_analytics["questions"]
        assert (
            state.question_analytics["questions"]["q1"]["question_text"]
            == "What is your favorite color?"
        )

    def test_load_demographic_analytics(self):
        """Test loading demographic analytics."""
        state = AnalyticsState()

        state.load_demographic_analytics("test-survey-id")

        # Check that demographic analytics were loaded
        assert state.analytics_loading is False
        assert state.analytics_error == ""
        assert state.demographic_analytics["total_responses"] == 150
        assert state.demographic_analytics["respondents_with_names"] == 120
        assert state.demographic_analytics["device_types"]["desktop"] == 80

    def test_load_user_surveys_analytics(self):
        """Test loading user surveys analytics."""
        state = AnalyticsState()

        state.load_user_surveys_analytics()

        # Check that user surveys analytics were loaded
        assert state.analytics_loading is False
        assert state.analytics_error == ""
        assert state.user_surveys_analytics["total_surveys"] == 5
        assert state.user_surveys_analytics["total_responses"] == 450
        assert len(state.user_surveys_analytics["surveys"]) == 1

    def test_export_analytics(self):
        """Test exporting analytics."""
        state = AnalyticsState()

        state.export_analytics("test-survey-id", "overview", "json")

        # Check that export job was created
        assert state.export_loading is False
        assert state.analytics_error == ""
        assert len(state.export_jobs) == 1
        assert state.export_jobs[0]["survey_id"] == "test-survey-id"
        assert state.export_jobs[0]["export_type"] == "overview"
        assert state.export_jobs[0]["format"] == "json"
        assert state.export_jobs[0]["status"] == "processing"
        assert state.current_export_id == state.export_jobs[0]["export_id"]

    def test_check_export_status(self):
        """Test checking export status."""
        state = AnalyticsState()

        # Create an export job first
        state.export_analytics("test-survey-id", "overview", "json")
        export_id = state.current_export_id

        # Check the status
        state.check_export_status(export_id)

        # Verify the job was updated
        job = next(job for job in state.export_jobs if job["export_id"] == export_id)
        assert job["status"] == "completed"
        assert job["download_url"] == f"/api/v1/analytics/export/{export_id}/download"

    def test_set_date_range(self):
        """Test setting date range."""
        state = AnalyticsState()

        state.set_date_range("2024-01-01", "2024-01-31")

        assert state.date_range_start == "2024-01-01"
        assert state.date_range_end == "2024-01-31"

    def test_set_export_type(self):
        """Test setting export type."""
        state = AnalyticsState()

        state.set_export_type("trends")

        assert state.selected_export_type == "trends"

    def test_set_export_format(self):
        """Test setting export format."""
        state = AnalyticsState()

        state.set_export_format("csv")

        assert state.selected_export_format == "csv"

    def test_set_selected_survey_for_analytics(self):
        """Test setting selected survey for analytics."""
        state = AnalyticsState()

        state.set_selected_survey_for_analytics("test-survey-id")

        assert state.selected_survey_for_analytics == "test-survey-id"

    def test_clear_analytics_error(self):
        """Test clearing analytics error."""
        state = AnalyticsState()
        state.analytics_error = "Test error"

        state.clear_analytics_error()

        assert state.analytics_error == ""

    def test_get_analytics_summary(self):
        """Test getting analytics summary."""
        state = AnalyticsState()

        # Load some analytics data
        with patch("time.sleep"):
            state.load_survey_analytics("test-survey-id")

        summary = state.get_analytics_summary()

        assert summary["has_survey_analytics"] is True
        assert summary["has_response_trends"] is False
        assert summary["has_question_analytics"] is False
        assert summary["has_demographic_analytics"] is False
        assert summary["has_user_surveys_analytics"] is False
        assert summary["total_export_jobs"] == 0
        assert summary["loading"] is False
        assert summary["error"] == ""

    def test_error_handling_in_load_survey_analytics(self):
        """Test error handling in load_survey_analytics."""
        state = AnalyticsState()

        # Mock time.sleep to raise an exception
        with patch("time.sleep", side_effect=Exception("Test error")):
            state.load_survey_analytics("test-survey-id")

        # Check that error was handled properly
        assert state.analytics_loading is False
        assert "Failed to load analytics" in state.analytics_error
        assert state.survey_analytics == {}

    def test_multiple_export_jobs(self):
        """Test handling multiple export jobs."""
        state = AnalyticsState()

        # Create multiple export jobs
        state.export_analytics("survey-1", "overview", "json")
        state.export_analytics("survey-2", "trends", "csv")
        state.export_analytics("survey-3", "questions", "pdf")

        # Check that all jobs were created
        assert len(state.export_jobs) == 3
        assert state.export_jobs[0]["export_type"] == "overview"
        assert state.export_jobs[1]["export_type"] == "trends"
        assert state.export_jobs[2]["export_type"] == "questions"
        assert state.export_jobs[0]["format"] == "json"
        assert state.export_jobs[1]["format"] == "csv"
        assert state.export_jobs[2]["format"] == "pdf"


class TestAnalyticsStateIntegration:
    """Test analytics state integration with other components."""

    def test_analytics_state_inheritance(self):
        """Test that AnalyticsState properly inherits from AppState."""
        state = AnalyticsState()

        # Check that it has AppState methods
        assert hasattr(state, "log_debug")
        assert hasattr(state, "log_error")
        assert hasattr(state, "log_info")

        # Check that it has AppState properties
        assert hasattr(state, "is_authenticated")
        assert hasattr(state, "user_email")
        assert hasattr(state, "current_page")

    def test_analytics_state_with_real_data(self):
        """Test analytics state with realistic data flow."""
        state = AnalyticsState()

        # Simulate a complete analytics workflow
        with patch("time.sleep"):
            # 1. Load survey analytics
            state.load_survey_analytics("real-survey-id")

            # 2. Load additional analytics
            state.load_response_trends("real-survey-id", 7)
            state.load_question_analytics("real-survey-id")
            state.load_demographic_analytics("real-survey-id")

            # 3. Create exports
            state.export_analytics("real-survey-id", "overview", "json")
            state.export_analytics("real-survey-id", "trends", "csv")

            # 4. Check export status
            for job in state.export_jobs:
                state.check_export_status(job["export_id"])

        # Verify the complete state
        assert state.survey_analytics["survey_id"] == "real-survey-id"
        assert len(state.response_trends) > 0
        assert state.question_analytics["total_responses"] > 0
        assert state.demographic_analytics["total_responses"] > 0
        assert len(state.export_jobs) == 2
        assert all(job["status"] == "completed" for job in state.export_jobs)

        # Verify summary
        summary = state.get_analytics_summary()
        assert summary["has_survey_analytics"] is True
        assert summary["has_response_trends"] is True
        assert summary["has_question_analytics"] is True
        assert summary["has_demographic_analytics"] is True
        assert summary["total_export_jobs"] == 2
