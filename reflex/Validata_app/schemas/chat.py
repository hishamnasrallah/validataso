import datetime
import uuid
from typing import Any

from pydantic import BaseModel, ConfigDict


class ChatMessageBase(BaseModel):
    role: str
    content: str
    message_type: str = "text"
    question_data: dict[str, Any] | None = None
    token_count: int


class ChatMessageCreate(ChatMessageBase):
    session_id: uuid.UUID


class ChatMessage(ChatMessageBase):
    id: uuid.UUID
    session_id: uuid.UUID
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)


class ChatSessionBase(BaseModel):
    user_id: uuid.UUID
    survey_id: uuid.UUID


class ChatSessionCreate(ChatSessionBase):
    pass


class ChatSession(ChatSessionBase):
    id: uuid.UUID
    messages: list[ChatMessage] = []
    model_config = ConfigDict(from_attributes=True)
