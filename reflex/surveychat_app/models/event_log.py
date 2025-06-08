from sqlalchemy import Column, String, DateTime, UUID, JSON
from sqlalchemy.sql import func
import uuid
from ..db.session import Base


class EventLog(Base):
    __tablename__ = "event_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    event_type = Column(String, nullable=False)  # e.g., "user_login", "survey_created"
    payload = Column(JSON, nullable=False)  # Additional event data in JSON format
    occurred_at = Column(DateTime(timezone=True), server_default=func.now())
