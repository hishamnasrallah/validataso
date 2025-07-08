"""SQLAlchemy Model for survey questions."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import (
    JSON,
    UUID,
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    inspect,
)
from sqlalchemy.sql import func
from sqlmodel import Field


class QuestionTypeEnum(str, PyEnum):
    """Returns a question type enum."""

    multiple_choice = "multiple_choice"
    text = "text"
    rating = "rating"
    yes_no = "yes_no"
    email = "email"
    number = "number"


class SurveyQuestion(rx.Model, table=True):
    """Generate a survey question model for Reflex-compatible SQLAlchemy."""

    __tablename__ = "survey_questions"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    survey_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("surveys.id"), nullable=False),
    )
    ordinal: int = Field(sa_column=Column(Integer, nullable=False))
    question_text: str = Field(sa_column=Column(String, nullable=False))
    question_type: QuestionTypeEnum = Field(
        default=QuestionTypeEnum.yes_no,
        sa_column=Column(
            Enum(QuestionTypeEnum, name="question_type_enum", native_enum=False),
            nullable=False,
        ),
    )
    description: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    required: bool = Field(default=False)
    conditions: list[dict] | None = Field(
        default_factory=list,
        sa_column=Column(JSON, nullable=True),
    )
    options: list[str] = Field(default_factory=list, sa_column=Column(JSON, nullable=False))
    min_value: int | None = Field(default=None, sa_column=Column(Integer, nullable=True))
    max_value: int | None = Field(default=None, sa_column=Column(Integer, nullable=True))
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )


@rx.serializer
def serialize_survey_question(msg: SurveyQuestion) -> dict:
    """Serialize survey question into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
