"""SQLAlchemy Model for chat messages."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import JSON, UUID, Column, DateTime, ForeignKey, Integer, String, inspect
from sqlalchemy.sql import func

from surveychat_app.db.session import Base


class ChatMessage(Base):
    """Generate a chat message model for sqlalchemy."""

    __tablename__ = "chat_messages"
    id: uuid.UUID = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    session_id: uuid.UUID = Column(
        UUID(as_uuid=True),
        ForeignKey("chat_sessions.id"),
        nullable=False,
    )
    role: str = Column(String, nullable=False)
    content: str = Column(String, nullable=False)
    message_type: str = Column(String, nullable=False, default="text")
    question_data: dict = Column(JSON, nullable=True, default=dict)
    token_count: int = Column(Integer, nullable=False)
    created_at: datetime = Column(DateTime(timezone=True), server_default=func.now())


@rx.serializer
def serialize_chat_message(msg: ChatMessage) -> dict:
    """Serialize chat message into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
