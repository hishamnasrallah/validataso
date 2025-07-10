import datetime
import uuid
from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, ConfigDict


class QuestionTypeEnum(str, Enum):
    multiple_choice = "multiple_choice"
    text = "text"
    rating = "rating"
    yes_no = "yes_no"
    email = "email"
    number = "number"


class SurveyQuestionBase(BaseModel):
    question_text: str
    question_type: QuestionTypeEnum
    ordinal: int
    description: Optional[str] = None
    required: bool = False
    options: List[str] = []
    min_value: Optional[int] = None
    max_value: Optional[int] = None
    conditions: List[dict] = []


class SurveyQuestionCreate(SurveyQuestionBase):
    survey_id: uuid.UUID


class SurveyQuestionUpdate(BaseModel):
    question_text: Optional[str] = None
    question_type: Optional[QuestionTypeEnum] = None
    ordinal: Optional[int] = None
    description: Optional[str] = None
    required: Optional[bool] = None
    options: Optional[List[str]] = None
    min_value: Optional[int] = None
    max_value: Optional[int] = None
    conditions: Optional[List[dict]] = None


class SurveyQuestion(SurveyQuestionBase):
    id: uuid.UUID
    survey_id: uuid.UUID
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)
