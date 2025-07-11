import uuid
import logging
from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from Validata_app.api.dependencies import get_current_user
from Validata_app.db.session import get_db
from Validata_app.models.user import User as UserModel
from Validata_app.schemas import survey as survey_schema
from Validata_app.schemas.survey_question import SurveyQuestionCreate
from Validata_app.services import survey_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post(
    "/meta-prompt",
    response_model=survey_schema.SurveyMetaPromptResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_survey_meta(
    meta_prompt_request: survey_schema.SurveyMetaPromptRequest,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Create a new survey meta prompt (initial survey object)."""
    try:
        logger.info(f"Creating survey meta-prompt for user {current_user.id}")
        logger.info(
            f"Request data: meta_prompt='{meta_prompt_request.meta_prompt}', ai_provider='{meta_prompt_request.ai_provider}', model='{meta_prompt_request.model}'"
        )

        survey = survey_service.create_survey_meta_prompt(
            db=db, meta_prompt_request=meta_prompt_request, user=current_user
        )

        logger.info(f"Survey created successfully with ID: {survey.id}")
        logger.info(f"Survey questions field type: {type(survey.questions)}")
        logger.info(f"Survey questions content: {survey.questions}")

        # Extract ai_provider and model from questions field
        ai_provider = None
        model = None
        if survey.questions and isinstance(survey.questions, dict):
            ai_provider = survey.questions.get("ai_provider")
            model = survey.questions.get("model")
            logger.info(f"Extracted ai_provider: {ai_provider}, model: {model}")
        else:
            logger.warning(f"Questions field is not a dict: {type(survey.questions)}")

        # Create response data
        response_data = {
            "id": survey.id,
            "user_id": survey.user_id,
            "meta_prompt": survey.meta_prompt,
            "created_at": survey.created_at,
            "status": survey.status,
            "ai_provider": ai_provider,
            "model": model,
            "questions": survey.questions,
        }

        logger.info(f"Response data prepared: {response_data}")

        response = survey_schema.SurveyMetaPromptResponse(**response_data)
        logger.info(f"Response object created successfully")

        return response

    except Exception as e:
        logger.error(f"Error creating survey meta-prompt: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create survey: {str(e)}",
        )


@router.get("/{survey_id}", response_model=survey_schema.Survey)
def read_survey(
    survey_id: uuid.UUID,
    current_user: Annotated[UserModel, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
):
    """
    Get a specific survey by its ID, including its questions.
    Ensures the survey belongs to the current authenticated user.
    """
    survey = survey_service.get_survey(db=db, survey_id=survey_id, user_id=current_user.id)  # type: ignore
    if not survey:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Survey not found")
    return survey


@router.post("/{survey_id}/questions", response_model=survey_schema.Survey)
def add_survey_questions(
    survey_id: uuid.UUID,
    questions_data: List[SurveyQuestionCreate],
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """
    Add questions to a specific survey. (Mocked for now)
    Ensures the survey belongs to the current authenticated user.
    """
    # First, get the survey and verify ownership
    survey = survey_service.get_survey(db=db, survey_id=survey_id, user_id=current_user.id)  # type: ignore
    if not survey:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Survey not found")

    # Then, add questions to this survey
    updated_survey = survey_service.add_questions_to_survey(
        db=db, survey=survey, questions_data=questions_data
    )
    return updated_survey


@router.patch("/{survey_id}", response_model=survey_schema.Survey)
def update_survey(
    survey_id: uuid.UUID,
    survey_update: survey_schema.SurveyUpdate,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """
    Update a survey's fields.
    Ensures the survey belongs to the current authenticated user.
    """
    survey = survey_service.get_survey(db=db, survey_id=survey_id, user_id=current_user.id)
    if not survey:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Survey not found")

    updated_survey = survey_service.update_survey(db=db, survey=survey, survey_update=survey_update)
    return updated_survey


@router.put("/{survey_id}/questions/{question_id}/conditions")
def update_question_conditions(
    survey_id: uuid.UUID,
    question_id: str,
    conditions: List[dict],
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """
    Update conditional logic for a specific question in a survey.
    Allows setting skip logic, early termination, and count-based conditions.
    """
    # First, get the survey and verify ownership
    survey = survey_service.get_survey(db=db, survey_id=survey_id, user_id=current_user.id)
    if not survey:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Survey not found")

    # Validate condition structure
    valid_actions = ["end_survey", "skip_to_question", "end_after_count", "skip_after_count"]
    for condition in conditions:
        if "action" not in condition:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Each condition must have an 'action' field",
            )
        if condition["action"] not in valid_actions:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid action. Must be one of: {valid_actions}",
            )

        # Validate required fields for each action type
        if condition["action"] in ["skip_to_question", "skip_after_count"]:
            if not condition.get("target_question_id"):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="skip actions require target_question_id",
                )

        if condition["action"] in ["end_after_count", "skip_after_count"]:
            if (
                not isinstance(condition.get("answer_count_limit"), int)
                or condition.get("answer_count_limit", 0) <= 0
            ):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="count-based actions require positive integer answer_count_limit",
                )

    # Update the question conditions
    try:
        updated_survey = survey_service.update_question_conditions(
            db=db, survey=survey, question_id=question_id, conditions=conditions
        )
        return {
            "message": "Question conditions updated successfully",
            "question_id": question_id,
            "conditions": conditions,
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update question conditions: {str(e)}",
        )
