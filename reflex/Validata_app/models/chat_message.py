"""SQLAlchemy model for chat messages."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import JSON, UUID, Column, DateTime, ForeignKey, Integer, String, inspect
from sqlalchemy.sql import func
from sqlmodel import Field


class ChatMessage(rx.Model, table=True):
    """Create a chat message model for sqlalchemy."""

    __tablename__ = "chat_messages"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    session_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("chat_sessions.id"), nullable=False),
    )
    role: str = Field(sa_column=Column(String, nullable=False))
    content: str = Field(sa_column=Column(String, nullable=False))
    message_type: str = Field(
        default="text",
        sa_column=Column(String, nullable=False, default="text"),
    )
    question_data: dict | None = Field(default=None, sa_column=Column(JSON, nullable=True))
    token_count: int = Field(sa_column=Column(Integer, nullable=False))
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )


@rx.serializer
def serialize_chat_message(msg: ChatMessage) -> dict:
    """Serialize ChatMessage object into a JSON-safe dict that reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
