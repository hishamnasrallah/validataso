import datetime
import uuid
from typing import Optional, Dict, Any

from pydantic import BaseModel, ConfigDict

from surveychat_app.models.survey_response import SurveyResponse


class ResponseCreate(BaseModel):
    """Schema for creating a survey response."""
    
    survey_id: str
    responses: Dict[str, Any]
    respondent_name: Optional[str] = None
    respondent_email: Optional[str] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None


class ResponseUpdate(BaseModel):
    """Schema for updating a survey response."""
    
    responses: Optional[Dict[str, Any]] = None
    respondent_name: Optional[str] = None
    respondent_email: Optional[str] = None


class Response(BaseModel):
    """Schema for survey response."""
    
    id: uuid.UUID
    survey_id: uuid.UUID
    submitted_at: datetime.datetime
    responses: Optional[Dict[str, Any]] = None
    respondent_name: Optional[str] = None
    respondent_email: Optional[str] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True) 