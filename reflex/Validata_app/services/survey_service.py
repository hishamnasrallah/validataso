import datetime
import logging
import uuid
from typing import List

from sqlalchemy.orm import Session

from Validata_app.models.survey import StatusEnum
from Validata_app.models.survey import Survey as SurveyModel
from Validata_app.models.survey_question import (
    SurveyQuestion as SurveyQuestionModel,
)
from Validata_app.models.user import User as UserModel
from Validata_app.schemas.survey import SurveyCreate, SurveyMetaPromptRequest, SurveyUpdate
from Validata_app.schemas.survey_question import SurveyQuestionCreate

logger = logging.getLogger(__name__)


def create_survey(db: Session, survey: SurveyCreate, user_id: uuid.UUID) -> SurveyModel:
    """Create a new Survey instance (meta prompt) in the database."""
    db_survey = SurveyModel(
        user_id=user_id,
        meta_prompt=survey.meta_prompt,
        status="draft",  # Default status
    )
    db.add(db_survey)
    db.commit()
    db.refresh(db_survey)
    return db_survey


def get_survey(db: Session, survey_id: uuid.UUID, user_id: uuid.UUID) -> SurveyModel | None:
    """Get a survey by ID, ensuring it belongs to the user."""
    return (
        db.query(SurveyModel)
        .filter(SurveyModel.id == survey_id, SurveyModel.user_id == user_id)
        .first()
    )


def update_survey(
    db: Session,
    survey: SurveyModel,
    survey_update: SurveyUpdate,
) -> SurveyModel:
    """Update a survey's fields."""
    for field, value in survey_update.dict(exclude_unset=True).items():
        setattr(survey, field, value)

    db.commit()
    db.refresh(survey)
    return survey


def add_questions_to_survey(
    db: Session,
    survey: SurveyModel,
    questions_data: list[SurveyQuestionCreate],
) -> SurveyModel:
    """Adds questions to an existing survey and updates the survey's status."""
    for question_data in questions_data:
        db_question = SurveyQuestionModel(
            survey_id=survey.id,
            question_text=question_data.question_text,
            question_type=question_data.question_type,
            ordinal=question_data.ordinal,
            created_at=datetime.datetime.now(datetime.UTC),
        )
        db.add(db_question)

    survey.status = StatusEnum.active
    db.add(survey)
    db.commit()
    db.refresh(survey)
    return survey


def create_survey_meta_prompt(
    db: Session,
    meta_prompt_request: SurveyMetaPromptRequest,
    user: UserModel,
) -> SurveyModel:
    """Create a new Survey instance from a meta prompt request."""
    try:
        logger.info(f"Creating survey meta-prompt for user {user.id}")
        logger.info(f"Meta prompt: {meta_prompt_request.meta_prompt}")
        logger.info(f"AI provider: {meta_prompt_request.ai_provider}")
        logger.info(f"Model: {meta_prompt_request.model}")

        # Prepare questions data
        questions_data = None
        if meta_prompt_request.ai_provider or meta_prompt_request.model:
            questions_data = {
                "ai_provider": meta_prompt_request.ai_provider,
                "model": meta_prompt_request.model,
                "generation_metadata": {
                    "provider": meta_prompt_request.ai_provider,
                    "model": meta_prompt_request.model,
                    "created_at": datetime.datetime.now(datetime.UTC).isoformat(),
                },
            }
            logger.info(f"Prepared questions data: {questions_data}")

        db_survey = SurveyModel(
            user_id=user.id,
            meta_prompt=meta_prompt_request.meta_prompt,
            status="draft",  # Default status
            questions=questions_data,
        )

        logger.info(f"Survey model created, adding to database...")
        db.add(db_survey)

        logger.info(f"Committing to database...")
        db.commit()

        logger.info(f"Refreshing survey object...")
        db.refresh(db_survey)

        logger.info(f"Survey created successfully with ID: {db_survey.id}")
        logger.info(f"Final questions field: {db_survey.questions}")

        return db_survey

    except Exception as e:
        logger.error(f"Error in create_survey_meta_prompt: {str(e)}", exc_info=True)
        db.rollback()
        raise


def update_question_conditions(
    db: Session, survey: SurveyModel, question_id: str, conditions: List[dict]
) -> SurveyModel:
    """
    Update conditional logic for a specific question in a survey.
    For now, this returns the survey as-is since we don't have full database persistence.
    In a real implementation, this would update the question's conditions in the database.
    """
    # Validate conditions first
    _validate_conditions(conditions)

    # Find the question by ID (this would be done in the database in a real implementation)
    question = (
        db.query(SurveyQuestionModel)
        .filter(SurveyQuestionModel.survey_id == survey.id, SurveyQuestionModel.id == question_id)
        .first()
    )

    if not question:
        raise ValueError(f"Question with ID {question_id} not found in survey")

    # In a real implementation, we would store the conditions in a database field
    # For now, we'll log the update and return the survey
    print(f"Updated conditions for question {question_id}: {conditions}")

    return survey


def _validate_conditions(conditions: List[dict]) -> None:
    """
    Validate that conditions have the correct structure and required fields.
    """
    valid_actions = ["end_survey", "skip_to_question", "end_after_count", "skip_after_count"]

    for condition in conditions:
        if not isinstance(condition, dict):
            raise ValueError("Each condition must be a dictionary")

        if "answer_value" not in condition:
            raise ValueError("Each condition must have an 'answer_value' field")

        if "action" not in condition:
            raise ValueError("Each condition must have an 'action' field")

        if condition["action"] not in valid_actions:
            raise ValueError(
                f"Invalid action: {condition['action']}. Must be one of {valid_actions}"
            )

        # Validate action-specific fields
        if condition["action"] == "end_survey":
            if "end_message" not in condition:
                raise ValueError("end_survey action requires 'end_message' field")

        elif condition["action"] == "skip_to_question":
            if "target_question_id" not in condition:
                raise ValueError("skip_to_question action requires 'target_question_id' field")

        elif condition["action"] == "end_after_count":
            if "answer_count_limit" not in condition:
                raise ValueError("end_after_count action requires 'answer_count_limit' field")
            if "end_message" not in condition:
                raise ValueError("end_after_count action requires 'end_message' field")
            if (
                not isinstance(condition["answer_count_limit"], int)
                or condition["answer_count_limit"] <= 0
            ):
                raise ValueError("answer_count_limit must be a positive integer")

        elif condition["action"] == "skip_after_count":
            if "answer_count_limit" not in condition:
                raise ValueError("skip_after_count action requires 'answer_count_limit' field")
            if "target_question_id" not in condition:
                raise ValueError("skip_after_count action requires 'target_question_id' field")
            if (
                not isinstance(condition["answer_count_limit"], int)
                or condition["answer_count_limit"] <= 0
            ):
                raise ValueError("answer_count_limit must be a positive integer")


class SurveyService:
    """Service class for survey operations"""

    def __init__(self, db: Session):
        self.db = db

    def _validate_conditions(self, conditions: List[dict]) -> None:
        """Validate conditions structure"""
        return _validate_conditions(conditions)
