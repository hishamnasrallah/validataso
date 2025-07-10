"""Unit tests for survey_service.py - comprehensive coverage with TDD approach."""

import uuid
from unittest.mock import Mock, patch

import pytest
from sqlalchemy.orm import Session
from Validata_app.models.survey import Survey as SurveyModel
from Validata_app.models.user import User as UserModel
from Validata_app.schemas.survey import SurveyCreate, SurveyMetaPromptRequest
from Validata_app.services.survey_service import (
    SurveyService,
    _validate_conditions,
    create_survey,
    create_survey_meta_prompt,
    get_survey,
)


class TestSurveyService:
    """Test suite for survey service functions."""

    def setup_method(self) -> None:
        """Set up test fixtures."""
        self.mock_db = Mock(spec=Session)
        self.sample_user_id = uuid.uuid4()
        self.sample_survey_id = uuid.uuid4()
        self.sample_survey_create = SurveyCreate(
            meta_prompt="Create a survey about customer satisfaction"
        )
        self.sample_user = Mock(spec=UserModel)
        self.sample_user.id = self.sample_user_id

    def test_create_survey_success(self) -> None:
        """Test successful survey creation."""
        mock_survey = Mock(spec=SurveyModel)
        mock_survey.id = self.sample_survey_id
        mock_survey.user_id = self.sample_user_id

        self.mock_db.add.return_value = None
        self.mock_db.commit.return_value = None
        self.mock_db.refresh.return_value = None

        with patch("Validata_app.services.survey_service.SurveyModel") as mock_survey_class:
            mock_survey_class.return_value = mock_survey
            result = create_survey(self.mock_db, self.sample_survey_create, self.sample_user_id)

            assert result == mock_survey
            self.mock_db.add.assert_called_once()
            self.mock_db.commit.assert_called_once()
            self.mock_db.refresh.assert_called_once_with(mock_survey)

    def test_get_survey_success(self) -> None:
        """Test successful survey retrieval."""
        mock_survey = Mock(spec=SurveyModel)
        mock_survey.id = self.sample_survey_id
        mock_survey.user_id = self.sample_user_id

        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = mock_survey
        self.mock_db.query.return_value = mock_query

        result = get_survey(self.mock_db, self.sample_survey_id, self.sample_user_id)

        assert result == mock_survey
        self.mock_db.query.assert_called_once_with(SurveyModel)

    def test_validate_conditions_end_survey(self) -> None:
        """Test _validate_conditions for end_survey action."""
        conditions = [{"answer_value": "yes", "action": "end_survey", "end_message": "Thank you!"}]

        # Should not raise exception
        _validate_conditions(conditions)

    def test_validate_conditions_invalid_action(self) -> None:
        """Test _validate_conditions with invalid action."""
        conditions = [
            {"answer_value": "yes", "action": "invalid_action", "end_message": "Thank you!"}
        ]

        with pytest.raises(ValueError, match="Invalid action"):
            _validate_conditions(conditions)

    def test_survey_service_class_init(self) -> None:
        """Test SurveyService class initialization."""
        service = SurveyService(self.mock_db)
        assert service.db == self.mock_db

    def test_create_survey_meta_prompt_with_model_selection(self) -> None:
        """Test successful survey meta prompt creation with model selection."""
        meta_prompt_request = SurveyMetaPromptRequest(
            meta_prompt="Create a customer satisfaction survey",
            ai_provider="openai",
            model="gpt-4o",
        )

        mock_survey = Mock(spec=SurveyModel)
        mock_survey.id = self.sample_survey_id
        mock_survey.user_id = self.sample_user_id
        mock_survey.meta_prompt = meta_prompt_request.meta_prompt

        self.mock_db.add.return_value = None
        self.mock_db.commit.return_value = None
        self.mock_db.refresh.return_value = None

        with patch("Validata_app.services.survey_service.SurveyModel") as mock_survey_class:
            mock_survey_class.return_value = mock_survey
            result = create_survey_meta_prompt(self.mock_db, meta_prompt_request, self.sample_user)

            assert result == mock_survey
            self.mock_db.add.assert_called_once()
            self.mock_db.commit.assert_called_once()
            self.mock_db.refresh.assert_called_once_with(mock_survey)

            # Verify the survey was created with model metadata
            mock_survey_class.assert_called_once()
            call_args = mock_survey_class.call_args
            assert call_args[1]["meta_prompt"] == "Create a customer satisfaction survey"
            assert call_args[1]["questions"]["ai_provider"] == "openai"
            assert call_args[1]["questions"]["model"] == "gpt-4o"
