from sqlalchemy import Column, UUID, ForeignKey
import uuid
from ..db.session import Base


class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id = Column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )  # This is the session_id
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    survey_id = Column(
        UUID(as_uuid=True), ForeignKey("surveys.id")
    )  # Nullable as per requirements
