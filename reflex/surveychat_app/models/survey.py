import uuid

from sqlalchemy import JSON, UUID, Boolean, Column, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from surveychat_app.db.session import Base


class Survey(Base):
    __tablename__ = "surveys"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=True,
    )  # Make nullable for now
    title = Column(String, nullable=False, default="Untitled Survey")
    description = Column(Text)
    welcome_title = Column(String)
    welcome_message = Column(Text)
    thank_you_message = Column(Text)
    topic = Column(String)
    is_published = Column(Boolean, default=False)
    meta_prompt = Column(String, nullable=True)  # The users raw prompt/intent
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    status = Column(
        String,
        nullable=False,
        default="draft",
    )  # like e.g "draft", "active", "completed"
    questions = Column(JSON)  # Store questions as JSON for simplicity

    # Relationship to responses
    responses = relationship("SurveyResponse", back_populates="survey")

    # Relationship to survey questions
    survey_questions = relationship("SurveyQuestion", back_populates="survey_parent")
