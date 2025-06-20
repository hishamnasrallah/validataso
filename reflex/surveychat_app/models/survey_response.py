from sqlalchemy import Column, String, DateTime, UUID, ForeignKey, JSON, Text
from sqlalchemy.sql import func
import uuid
from ..db.session import Base
from sqlalchemy.orm import relationship


class SurveyResponse(Base):
    __tablename__ = "survey_responses"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    survey_id = Column(UUID(as_uuid=True), ForeignKey("surveys.id", ondelete="CASCADE"), nullable=False)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    respondent_email = Column(String)
    respondent_name = Column(String)
    responses = Column(JSON)  # Store responses as JSON
    ip_address = Column(String)
    user_agent = Column(Text)
    
    # Legacy fields for compatibility
    respondent_uid = Column(String, nullable=True)  # Identifier for the person taking the survey
    answers = Column(JSON, nullable=True)  # Stores all answers in JSON format
    
    # Relationship to survey
    survey = relationship("Survey", back_populates="responses")
