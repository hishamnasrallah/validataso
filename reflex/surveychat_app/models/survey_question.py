"""SQLAlchemy Model for survey questions."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import (
    JSON,
    UUID,
    Boolean,
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    inspect,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from surveychat_app.db.session import Base


class QuestionTypeEnum(str, PyEnum):
    """Returns a question type enum."""

    multiple_choice = "multiple_choice"
    text = "text"
    rating = "rating"
    yes_no = "yes_no"
    email = "email"
    number = "number"


class SurveyQuestion(Base):
    """Generate a survey question model for sqlalchemy."""

    __tablename__ = "survey_questions"

    id: uuid.UUID = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    survey_id: uuid.UUID = Column(UUID(as_uuid=True), ForeignKey("surveys.id"), nullable=False)
    ordinal: int = Column(Integer, nullable=False)
    question_text: str = Column(String, nullable=False)
    question_type: QuestionTypeEnum = Column(
        Enum(QuestionTypeEnum, name="question_type_enum", native_enum=False),
        nullable=False,
        default="yes_no",
    )
    description: str | None = Column(Text, nullable=True, default=None)
    required: bool = Column(Boolean, default=False)
    conditions: list[dict] | None = Column(JSON, nullable=True, default=list)
    options: list[str] = Column(JSON, nullable=False, default=list)
    min_value: int | None = Column(Integer, nullable=True, default=None)
    max_value: int | None = Column(Integer, nullable=True, default=None)
    created_at: datetime = Column(DateTime(timezone=True), server_default=func.now())
    survey_parent = relationship("Survey", back_populates="survey_questions")


@rx.serializer
def serialize_survey_question(msg: SurveyQuestion) -> dict:
    """Serialize survey question into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
