import datetime
import uuid
from enum import Enum

from pydantic import BaseModel, ConfigDict


class StatusEnum(str, Enum):
    draft = "draft"
    active = "active"
    completed = "completed"


class SurveyBase(BaseModel):
    title: str = "Untitled Survey"
    description: str | None = None
    welcome_title: str | None = None
    welcome_message: str | None = None
    thank_you_message: str | None = None
    topic: str | None = None
    is_published: bool = False
    meta_prompt: str | None = None


class SurveyCreate(SurveyBase):
    pass


class SurveyUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    welcome_title: str | None = None
    welcome_message: str | None = None
    thank_you_message: str | None = None
    topic: str | None = None
    is_published: bool = False
    meta_prompt: str | None = None
    status: StatusEnum | None = None


class Survey(SurveyBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    status: StatusEnum = StatusEnum.draft
    questions: dict | None = None
    model_config = ConfigDict(from_attributes=True)


class SurveyMetaPromptRequest(BaseModel):
    meta_prompt: str
    ai_provider: str | None = "ollama"  # ollama, openai, anthropic, custom
    model: str | None = "deepseek-r1:latest"  # specific model name


class SurveyMetaPromptResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    meta_prompt: str
    created_at: datetime.datetime
    status: StatusEnum = StatusEnum.draft
    ai_provider: str | None = None
    model: str | None = None
    questions: dict | None = None
    model_config = ConfigDict(from_attributes=True)
