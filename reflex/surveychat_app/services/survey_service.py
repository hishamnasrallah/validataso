import uuid
import datetime  # Not strictly needed for the current functions, but good for future
from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.user import User as UserModel
from ..models.survey import Survey as SurveyModel  # Fixed typo in import
from ..models.survey_question import (
    SurveyQuestion as SurveyQuestionModel,
)  # Correct spelling for this model
from ..schemas import survey as survey_schema
from ..schemas.survey import SurveyCreate, SurveyUpdate, SurveyMetaPromptRequest


def create_survey(db: Session, survey: SurveyCreate, user_id: uuid.UUID) -> SurveyModel:
    """
    Creates a new Survey instance (meta prompt) in the database.
    """
    db_survey = SurveyModel(
        user_id=user_id,
        meta_prompt=survey.meta_prompt,
        status="draft",  # Default status
    )
    db.add(db_survey)
    db.commit()
    db.refresh(db_survey)
    return db_survey


def get_survey(
    db: Session, survey_id: uuid.UUID, user_id: uuid.UUID
) -> SurveyModel | None:
    """Get a survey by ID, ensuring it belongs to the user."""
    return (
        db.query(SurveyModel)
        .filter(SurveyModel.id == survey_id, SurveyModel.user_id == user_id)
        .first()
    )


def update_survey(
    db: Session,
    survey: SurveyModel,  # Instance of the Survey model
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
    questions_data: List[survey_schema.SurveyQuestionCreate],
) -> SurveyModel:
    """
    Adds questions to an existing survey.
    Updates the survey's status.
    """
    for question_data in questions_data:
        db_question = SurveyQuestionModel(
            survey_id=survey.id,
            question_text=question_data.question_text,
            question_type=question_data.question_type,
            ordinal=question_data.ordinal,
            created_at=datetime.datetime.now(
                datetime.timezone.utc
            ),  # Add created_at field
        )
        db.add(db_question)

    survey.status = "questions_added"
    db.add(survey)
    db.commit()
    db.refresh(survey)
    return survey


def create_survey_meta_prompt(
    db: Session, meta_prompt_request: SurveyMetaPromptRequest, user: UserModel
) -> SurveyModel:
    """
    Creates a new Survey instance from a meta prompt request.
    """
    db_survey = SurveyModel(
        user_id=user.id,
        meta_prompt=meta_prompt_request.meta_prompt,
        status="draft",  # Default status
    )
    db.add(db_survey)
    db.commit()
    db.refresh(db_survey)
    return db_survey


def update_question_conditions(
    db: Session, survey: SurveyModel, question_id: str, conditions: List[dict]
) -> SurveyModel:
    """
    Update conditional logic for a specific question in a survey.
    For now, this returns the survey as-is since we don't have full database persistence.
    In a real implementation, this would update the question's conditions in the database.
    """
    # Find the question by ID (this would be done in the database in a real implementation)
    question = (
        db.query(SurveyQuestionModel)
        .filter(
            SurveyQuestionModel.survey_id == survey.id,
            SurveyQuestionModel.id == question_id
        )
        .first()
    )
    
    if not question:
        raise ValueError(f"Question with ID {question_id} not found in survey")
    
    # In a real implementation, we would store the conditions in a database field
    # For now, we'll log the update and return the survey
    print(f"Updated conditions for question {question_id}: {conditions}")
    
    return survey
