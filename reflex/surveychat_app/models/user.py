"""SQLAlchemy Model for user information."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import UUID, Column, DateTime, String, inspect
from sqlalchemy.sql import func

from surveychat_app.db.session import Base


class User(Base):
    """Generate a user information model for sqlalchemy."""

    __tablename__ = "users"

    id: uuid.UUID = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    email: str = Column(
        String,
        unique=True,
        nullable=False,
    )
    hashed_password = Column(String, nullable=False)
    role: str = Column(String, nullable=False)
    created_at: datetime = Column(DateTime(timezone=True), server_default=func.now())
    updated_at: datetime = Column(DateTime(timezone=True), onupdate=func.now())


@rx.serializer
def serialize_user(msg: User) -> dict:
    """Serialize user information into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
