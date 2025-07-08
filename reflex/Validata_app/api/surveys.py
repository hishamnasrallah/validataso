from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import Column, String, Text, Boolean, JSON, DateTime, Integer, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
import json

from ..db.session import get_db, Base
from ..models.survey import Survey as DBSurvey
from ..models.survey_response import SurveyResponse as DBSurveyResponse

router = APIRouter()

# API Endpoints

# Pydantic Models
class SurveyCreate(BaseModel):
    id: Optional[str] = None
    title: str
    description: Optional[str] = ""
    welcome_title: Optional[str] = ""
    welcome_message: Optional[str] = ""
    thank_you_message: Optional[str] = ""
    topic: Optional[str] = ""
    is_published: bool = False
    questions: List[Dict[str, Any]] = []

class SurveyResponse(BaseModel):
    id: str
    title: str
    description: str
    welcome_title: str
    welcome_message: str
    thank_you_message: str
    topic: str
    is_published: bool
    created_at: datetime
    updated_at: datetime
    questions: List[Dict[str, Any]]
    response_count: int = 0

class ResponseSubmit(BaseModel):
    survey_id: str
    responses: Dict[str, Any]
    respondent_email: Optional[str] = None
    respondent_name: Optional[str] = None

class ResponseData(BaseModel):
    id: str
    survey_id: str
    submitted_at: datetime
    respondent_email: Optional[str]
    respondent_name: Optional[str]
    responses: Dict[str, Any]

# API Endpoints
@router.post("/surveys", response_model=SurveyResponse)
def create_or_update_survey(survey: SurveyCreate, db: Session = Depends(get_db)):
    """Create or update a survey"""
    try:
        # Check if survey exists
        db_survey = None
        if survey.id:
            try:
                survey_id_uuid = uuid.UUID(survey.id)
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid survey ID format")
            db_survey = db.query(DBSurvey).filter(DBSurvey.id == survey_id_uuid).first()
        
        if db_survey:
            # Update existing survey
            db_survey.title = survey.title
            db_survey.description = survey.description
            db_survey.welcome_title = survey.welcome_title
            db_survey.welcome_message = survey.welcome_message
            db_survey.thank_you_message = survey.thank_you_message
            db_survey.topic = survey.topic
            db_survey.is_published = survey.is_published
            db_survey.questions = survey.questions
            db_survey.updated_at = datetime.utcnow()
        else:
            # Create new survey
            survey_id = uuid.UUID(survey.id) if survey.id else uuid.uuid4()
            db_survey = DBSurvey(
                id=survey_id,
                title=survey.title,
                description=survey.description,
                welcome_title=survey.welcome_title,
                welcome_message=survey.welcome_message,
                thank_you_message=survey.thank_you_message,
                topic=survey.topic,
                is_published=survey.is_published,
                questions=survey.questions,
                status="draft"  # Set default status
            )
            db.add(db_survey)
        
        db.commit()
        db.refresh(db_survey)
        
        # Get response count
        response_count = db.query(DBSurveyResponse).filter(DBSurveyResponse.survey_id == db_survey.id).count()
        
        return SurveyResponse(
            id=str(db_survey.id),
            title=db_survey.title,
            description=db_survey.description or "",
            welcome_title=db_survey.welcome_title or "",
            welcome_message=db_survey.welcome_message or "",
            thank_you_message=db_survey.thank_you_message or "",
            topic=db_survey.topic or "",
            is_published=db_survey.is_published,
            created_at=db_survey.created_at,
            updated_at=db_survey.updated_at,
            questions=db_survey.questions or [],
            response_count=response_count
        )
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to save survey: {str(e)}")

@router.get("/surveys", response_model=List[SurveyResponse])
def get_surveys(db: Session = Depends(get_db)):
    """Get all surveys for the current user"""
    try:
        surveys = db.query(DBSurvey).order_by(DBSurvey.updated_at.desc()).all()
        
        result = []
        for survey in surveys:
            response_count = db.query(DBSurveyResponse).filter(DBSurveyResponse.survey_id == survey.id).count()
            result.append(SurveyResponse(
                id=str(survey.id),
                title=survey.title,
                description=survey.description or "",
                welcome_title=survey.welcome_title or "",
                welcome_message=survey.welcome_message or "",
                thank_you_message=survey.thank_you_message or "",
                topic=survey.topic or "",
                is_published=survey.is_published,
                created_at=survey.created_at,
                updated_at=survey.updated_at,
                questions=survey.questions or [],
                response_count=response_count
            ))
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get surveys: {str(e)}")

@router.get("/surveys/{survey_id}", response_model=SurveyResponse)
def get_survey(survey_id: str, db: Session = Depends(get_db)):
    """Get a specific survey by ID"""
    try:
        try:
            survey_id_uuid = uuid.UUID(survey_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="Survey not found")
        survey = db.query(DBSurvey).filter(DBSurvey.id == survey_id_uuid).first()
        if not survey:
            raise HTTPException(status_code=404, detail="Survey not found")
        
        response_count = db.query(DBSurveyResponse).filter(DBSurveyResponse.survey_id == survey.id).count()
        
        return SurveyResponse(
            id=str(survey.id),
            title=survey.title,
            description=survey.description or "",
            welcome_title=survey.welcome_title or "",
            welcome_message=survey.welcome_message or "",
            thank_you_message=survey.thank_you_message or "",
            topic=survey.topic or "",
            is_published=survey.is_published,
            created_at=survey.created_at,
            updated_at=survey.updated_at,
            questions=survey.questions or [],
            response_count=response_count
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get survey: {str(e)}")

@router.delete("/surveys/{survey_id}")
def delete_survey(survey_id: str, db: Session = Depends(get_db)):
    """Delete a survey and all its responses"""
    try:
        try:
            survey_id_uuid = uuid.UUID(survey_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="Survey not found")
        survey = db.query(DBSurvey).filter(DBSurvey.id == survey_id_uuid).first()
        if not survey:
            raise HTTPException(status_code=404, detail="Survey not found")
        
        # Delete all responses first
        db.query(DBSurveyResponse).filter(DBSurveyResponse.survey_id == survey_id_uuid).delete()
        
        # Delete the survey
        db.delete(survey)
        db.commit()
        
        return {"message": "Survey deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status__code=500, detail=f"Failed to delete survey: {str(e)}")

@router.post("/surveys/{survey_id}/responses", response_model=ResponseData)
def submit_response(survey_id: str, response: ResponseSubmit, db: Session = Depends(get_db)):
    """Submit a response to a survey"""
    try:
        # Check if survey exists and is published
        try:
            survey_id_uuid = uuid.UUID(survey_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="Survey not found")
        survey = db.query(DBSurvey).filter(DBSurvey.id == survey_id_uuid).first()
        if not survey:
            raise HTTPException(status_code=404, detail="Survey not found")
        
        if not survey.is_published:
            raise HTTPException(status_code=400, detail="Survey is not published")
        
        # Create response
        db_response = DBSurveyResponse(
            survey_id=survey_id_uuid,
            responses=response.responses,
            respondent_email=response.respondent_email,
            respondent_name=response.respondent_name
        )
        
        db.add(db_response)
        db.commit()
        db.refresh(db_response)
        
        return ResponseData(
            id=db_response.id,
            survey_id=str(db_response.survey_id),
            submitted_at=db_response.submitted_at,
            respondent_email=db_response.respondent_email,
            respondent_name=db_response.respondent_name,
            responses=db_response.responses
        )
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to submit response: {str(e)}")

@router.get("/surveys/{survey_id}/responses", response_model=List[ResponseData])
def get_survey_responses(survey_id: str, db: Session = Depends(get_db)):
    """Get all responses for a survey"""
    try:
        try:
            survey_id_uuid = uuid.UUID(survey_id)
        except ValueError:
            raise HTTPException(status_code=404, detail="Survey not found")
        survey = db.query(DBSurvey).filter(DBSurvey.id == survey_id_uuid).first()
        if not survey:
            raise HTTPException(status_code=404, detail="Survey not found")
        
        responses = db.query(DBSurveyResponse).filter(
            DBSurveyResponse.survey_id == survey_id_uuid
        ).order_by(DBSurveyResponse.submitted_at.desc()).all()
        
        return [
            ResponseData(
                id=resp.id,
                survey_id=str(resp.survey_id),
                submitted_at=resp.submitted_at,
                respondent_email=resp.respondent_email,
                respondent_name=resp.respondent_name,
                responses=resp.responses
            )
            for resp in responses
        ]
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get responses: {str(e)}") 