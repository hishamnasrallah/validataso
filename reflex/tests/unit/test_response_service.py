"""Unit tests for response_service.py - comprehensive coverage with TDD approach."""

import pytest
import uuid
from unittest.mock import Mock, patch, MagicMock
from sqlalchemy.orm import Session
from Validata_app.services.response_service import (
    create_response,
    get_survey_responses,
    get_response_by_id,
    delete_response,
)
from Validata_app.models.survey_response import SurveyResponse
from Validata_app.schemas.response import ResponseCreate


class TestResponseService:
    """Test suite for response service functions."""

    def setup_method(self):
        """Set up test fixtures."""
        self.mock_db = Mock(spec=Session)
        self.sample_survey_id = str(uuid.uuid4())
        self.sample_response_id = str(uuid.uuid4())
        self.sample_response_data = ResponseCreate(
            survey_id=self.sample_survey_id,
            responses={"question_1": "answer_1", "question_2": "answer_2"},
            respondent_name="John Doe",
            respondent_email="john.doe@example.com",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

    def test_create_response_success(self):
        """Test successful response creation."""
        mock_response = Mock(spec=SurveyResponse)
        mock_response.id = uuid.uuid4()
        self.mock_db.add.return_value = None
        self.mock_db.commit.return_value = None
        self.mock_db.refresh.return_value = None

        with patch('Validata_app.services.response_service.SurveyResponse') as mock_response_class:
            mock_response_class.return_value = mock_response
            result = create_response(self.mock_db, self.sample_response_data)

            assert result == mock_response
            self.mock_db.add.assert_called_once()
            self.mock_db.commit.assert_called_once()
            self.mock_db.refresh.assert_called_once_with(mock_response)

    def test_create_response_invalid_uuid(self):
        """Test create_response with invalid UUID."""
        invalid_data = ResponseCreate(
            survey_id="invalid-uuid",
            responses={"question_1": "answer_1"},
            respondent_name="John Doe",
            respondent_email="john.doe@example.com",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        result = create_response(self.mock_db, invalid_data)
        assert result is None
        self.mock_db.rollback.assert_called_once()

    def test_create_response_database_error(self):
        """Test create_response with database error."""
        self.mock_db.add.side_effect = Exception("Database error")

        result = create_response(self.mock_db, self.sample_response_data)
        assert result is None
        self.mock_db.rollback.assert_called_once()

    def test_get_survey_responses_success(self):
        """Test successful retrieval of survey responses."""
        mock_responses = [Mock(spec=SurveyResponse) for _ in range(3)]
        mock_query = Mock()
        mock_query.filter.return_value.all.return_value = mock_responses
        self.mock_db.query.return_value = mock_query

        result = get_survey_responses(self.mock_db, self.sample_survey_id)

        assert result == mock_responses
        assert len(result) == 3
        self.mock_db.query.assert_called_once_with(SurveyResponse)

    def test_get_response_by_id_success(self):
        """Test successful retrieval of response by ID."""
        mock_response = Mock(spec=SurveyResponse)
        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = mock_response
        self.mock_db.query.return_value = mock_query

        result = get_response_by_id(self.mock_db, self.sample_response_id)

        assert result == mock_response
        self.mock_db.query.assert_called_once_with(SurveyResponse)

    def test_delete_response_success(self):
        """Test successful response deletion."""
        mock_response = Mock(spec=SurveyResponse)
        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = mock_response
        self.mock_db.query.return_value = mock_query

        result = delete_response(self.mock_db, self.sample_response_id)

        assert result is True
        self.mock_db.delete.assert_called_once_with(mock_response)
        self.mock_db.commit.assert_called_once()
