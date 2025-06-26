"""Model for chat sessions."""

import uuid

import reflex as rx
from sqlalchemy import UUID, Column, ForeignKey, inspect

from surveychat_app.db.session import Base


class ChatSession(Base):
    """Generate a chat session model for sqlalchemy."""

    __tablename__ = "chat_sessions"

    id: uuid.UUID = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    user_id: uuid.UUID = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False,
    )
    survey_id: uuid.UUID = Column(
        UUID(as_uuid=True),
        ForeignKey("surveys.id"),
    )


@rx.serializer
def serialize_chat_session(msg: ChatSession) -> dict:
    """Serialize chat session object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
