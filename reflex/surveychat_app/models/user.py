"""SQLAlchemy model for user information."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import UUID, Column, DateTime, String, inspect
from sqlalchemy.sql import func
from sqlmodel import Field


class User(rx.Model, table=True):
    """Create a user information model for sqlalchemy."""

    __tablename__ = "users"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    email: str = Field(sa_column=Column(String, unique=True, nullable=False))
    hashed_password: str = Field(sa_column=Column(String, nullable=False))
    role: str = Field(sa_column=Column(String, nullable=False))
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), onupdate=func.now()))


@rx.serializer
def serialize_user(msg: User) -> dict:
    """Serialize user information into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
