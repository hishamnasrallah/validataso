import uuid
import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, ConfigDict


class SurveyBase(BaseModel):
    meta_prompt: Optional[str] = ""


class SurveyCreate(SurveyBase):
    pass


class SurveyUpdate(BaseModel):
    meta_prompt: Optional[str] = None
    status: Optional[str] = None


class SurveyQuestionBase(BaseModel):
    question_text: str
    question_type: str  # e.g., "multiple_choice", "text", "rating"
    ordinal: int  # To maintain order


class SurveyQuestionCreate(SurveyQuestionBase):
    pass


class SurveyQuestion(SurveyQuestionBase):
    id: uuid.UUID
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)


class Survey(SurveyBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.datetime
    status: str = "draft"
    questions: List[SurveyQuestion] = []
    model_config = ConfigDict(from_attributes=True)


class SurveyMetaPromptRequest(BaseModel):
    meta_prompt: str


class SurveyMetaPromptResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    meta_prompt: str
    created_at: datetime.datetime
    status: str = "draft"
    model_config = ConfigDict(from_attributes=True)
