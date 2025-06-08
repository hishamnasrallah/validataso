from sqlalchemy import Column, String, DateTime, UUID, ForeignKey, Integer
from sqlalchemy.sql import func
import uuid
from ..db.session import Base


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(
        UUID(as_uuid=True), ForeignKey("chat_sessions.id"), nullable=False
    )
    role = Column(String, nullable=False)  # e.g., "user", "assistant", "system"
    content = Column(String, nullable=False)
    token_count = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
