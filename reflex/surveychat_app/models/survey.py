import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import JSON, UUID, Boolean, Column, DateTime, ForeignKey, String, Text, inspect
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from surveychat_app.db.session import Base


class Survey(Base):
    """Generate a survey model for sqlalchemy."""

    __tablename__ = "surveys"

    id: uuid.UUID = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: uuid.UUID = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=True,
    )
    title: str = Column(String, nullable=False, default="Untitled Survey")
    description: str | None = Column(Text)
    welcome_title: str | None = Column(String)
    welcome_message: str | None = Column(Text)
    thank_you_message: str | None = Column(Text)
    topic: str | None = Column(String)
    is_published: bool = Column(Boolean, default=False)
    meta_prompt: str | None = Column(String, nullable=True)  # The users raw prompt/intent
    created_at: datetime = Column(DateTime(timezone=True), server_default=func.now())
    updated_at: datetime = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
    status: str = Column(
        String,
        nullable=False,
        default="draft",
    )  # like e.g "draft", "active", "completed"
    questions: dict = Column(JSON, nullable=True, default=dict)

    # Relationship to responses
    responses = relationship("SurveyResponse", back_populates="survey")

    # Relationship to survey questions
    survey_questions = relationship("SurveyQuestion", back_populates="survey_parent")


@rx.serializer
def serialize_survey(msg: Survey) -> dict:
    """Serialize survey object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
