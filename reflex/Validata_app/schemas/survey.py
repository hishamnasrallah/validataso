import datetime
import uuid
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict


class StatusEnum(str, Enum):
    draft = "draft"
    active = "active"
    completed = "completed"


class SurveyBase(BaseModel):
    title: str = "Untitled Survey"
    description: Optional[str] = None
    welcome_title: Optional[str] = None
    welcome_message: Optional[str] = None
    thank_you_message: Optional[str] = None
    topic: Optional[str] = None
    is_published: bool = False
    meta_prompt: Optional[str] = None


class SurveyCreate(SurveyBase):
    pass


class SurveyUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    welcome_title: Optional[str] = None
    welcome_message: Optional[str] = None
    thank_you_message: Optional[str] = None
    topic: Optional[str] = None
    is_published: Optional[bool] = None
    meta_prompt: Optional[str] = None
    status: Optional[StatusEnum] = None


class Survey(SurveyBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    status: StatusEnum = StatusEnum.draft
    questions: Optional[dict] = None
    model_config = ConfigDict(from_attributes=True)


class SurveyMetaPromptRequest(BaseModel):
    meta_prompt: str
    ai_provider: Optional[str] = "ollama"  # ollama, openai, anthropic, custom
    model: Optional[str] = "deepseek-r1:latest"  # specific model name


class SurveyMetaPromptResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    meta_prompt: str
    created_at: datetime.datetime
    status: StatusEnum = StatusEnum.draft
    ai_provider: Optional[str] = None
    model: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)
