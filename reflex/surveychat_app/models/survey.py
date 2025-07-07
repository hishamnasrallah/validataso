"""SQLAlchemy Model for surveys."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import (
    JSON,
    UUID,
    Column,
    DateTime,
    ForeignKey,
    String,
    inspect,
)
from sqlalchemy.sql import func
from sqlmodel import Field


class StatusEnum(str, PyEnum):
    """Returns a status enum."""

    draft = "draft"
    active = "active"
    completed = "completed"


class Survey(rx.Model, table=True):
    """Create a survey model for sqlalchemy."""

    __tablename__ = "surveys"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    user_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
    )
    title: str = Field(default="Untitled Survey", sa_column=Column(String, nullable=False, default="Untitled Survey"))
    description: str | None = None
    welcome_title: str | None = None
    welcome_message: str | None = None
    thank_you_message: str | None = None
    topic: str | None = None
    is_published: bool = False
    meta_prompt: str | None = None
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )
    updated_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now()),
    )
    status: StatusEnum = Field(default=StatusEnum.draft)
    questions: dict | None = Field(default=None, sa_column=Column(JSON))


@rx.serializer
def serialize_survey(msg: Survey) -> dict:
    """Serialize survey object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
