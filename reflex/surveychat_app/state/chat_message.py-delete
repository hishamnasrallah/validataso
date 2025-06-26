from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    session_id: UUID
    role: str
    content: str
    token_count: int
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        orm_mode = True
