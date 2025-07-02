"""SQLAlchemy model for chat sessions."""

import uuid

import reflex as rx
from sqlalchemy import UUID, Column, ForeignKey, inspect
from sqlmodel import Field


class ChatSession(rx.Model, table=True):
    """Create a chat session model for sqlalchemy."""

    __tablename__ = "chat_sessions"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    user_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
    )
    survey_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("surveys.id"), nullable=False),
    )


@rx.serializer
def serialize_chat_session(msg: ChatSession) -> dict:
    """Serialize chat session object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
