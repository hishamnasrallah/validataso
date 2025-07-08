"""SQLAlchemy Model for survey responses."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import JSON, UUID, Column, DateTime, ForeignKey, Text, inspect
from sqlalchemy.sql import func
from sqlmodel import Field


class SurveyResponse(rx.Model, table=True):
    """Generate a survey response model for sqlalchemy."""

    __tablename__ = "survey_responses"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    survey_id: uuid.UUID = Field(
        sa_column=Column(
            UUID(as_uuid=True),
            ForeignKey("surveys.id", ondelete="CASCADE"),
            nullable=False,
        ),
    )
    submitted_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )
    respondent_email: str | None = None
    respondent_name: str | None = None
    responses: dict | None = Field(default=None, sa_column=Column(JSON))
    ip_address: str | None = None
    user_agent: str | None = Field(default=None, sa_column=Column(Text))

    # Legacy fields
    respondent_uid: str | None = None
    answers: dict | None = Field(default=None, sa_column=Column(JSON))


@rx.serializer
def serialize_survey_response(msg: SurveyResponse) -> dict:
    """Serialize survey response into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
