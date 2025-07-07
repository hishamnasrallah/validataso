"""Service for handling survey responses."""

import logging
from typing import List, Optional
from sqlalchemy.orm import Session

from surveychat_app.models.survey_response import SurveyResponse
from surveychat_app.schemas.response import ResponseCreate, Response

logger = logging.getLogger(__name__)


def create_response(db: Session, response_data: ResponseCreate) -> Optional[SurveyResponse]:
    """Create a new survey response."""
    try:
        logger.info(f"Creating response for survey {response_data.survey_id}")
        
        # Convert survey_id string to UUID
        import uuid
        survey_id = uuid.UUID(response_data.survey_id)
        
        db_response = SurveyResponse(
            survey_id=survey_id,
            responses=response_data.responses,
            respondent_name=response_data.respondent_name,
            respondent_email=response_data.respondent_email,
            ip_address=response_data.ip_address,
            user_agent=response_data.user_agent,
        )
        
        db.add(db_response)
        db.commit()
        db.refresh(db_response)
        
        logger.info(f"Successfully created response with ID {db_response.id}")
        return db_response
        
    except Exception as e:
        logger.error(f"Error creating response: {str(e)}")
        db.rollback()
        return None


def get_survey_responses(db: Session, survey_id: str) -> List[SurveyResponse]:
    """Get all responses for a survey."""
    try:
        logger.info(f"Getting responses for survey {survey_id}")
        
        import uuid
        survey_uuid = uuid.UUID(survey_id)
        
        responses = db.query(SurveyResponse).filter(
            SurveyResponse.survey_id == survey_uuid
        ).all()
        
        logger.info(f"Found {len(responses)} responses for survey {survey_id}")
        return responses
        
    except Exception as e:
        logger.error(f"Error getting survey responses: {str(e)}")
        return []


def get_response_by_id(db: Session, response_id: str) -> Optional[SurveyResponse]:
    """Get a specific response by ID."""
    try:
        logger.info(f"Getting response {response_id}")
        
        import uuid
        response_uuid = uuid.UUID(response_id)
        
        response = db.query(SurveyResponse).filter(
            SurveyResponse.id == response_uuid
        ).first()
        
        return response
        
    except Exception as e:
        logger.error(f"Error getting response {response_id}: {str(e)}")
        return None


def delete_response(db: Session, response_id: str) -> bool:
    """Delete a survey response."""
    try:
        logger.info(f"Deleting response {response_id}")
        
        import uuid
        response_uuid = uuid.UUID(response_id)
        
        response = db.query(SurveyResponse).filter(
            SurveyResponse.id == response_uuid
        ).first()
        
        if response:
            db.delete(response)
            db.commit()
            logger.info(f"Successfully deleted response {response_id}")
            return True
        else:
            logger.warning(f"Response {response_id} not found")
            return False
            
    except Exception as e:
        logger.error(f"Error deleting response {response_id}: {str(e)}")
        db.rollback()
        return False 