from sqlalchemy import Column, String, Integer, UUID, ForeignKey, DateTime
from sqlalchemy.sql import func
import uuid
from ..db.session import Base
from sqlalchemy.orm import relationship  # Added for relationship


class SurveyQuestion(Base):
    __tablename__ = "survey_questions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    survey_id = Column(UUID(as_uuid=True), ForeignKey("surveys.id"), nullable=False)
    ordinal = Column(Integer, nullable=False)  # The order/position of the question
    question_text = Column(String, nullable=False)
    question_type = Column(
        String, nullable=False
    )  # e.g., "multiple_choice", "text", "rating"
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    survey_parent = relationship(
        "Survey", back_populates="survey_questions"
    )  # Relationship is to class "Survey"
