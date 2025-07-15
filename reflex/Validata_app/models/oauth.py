"""SQLAlchemy Model for OAuth accounts."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import UUID, Column, DateTime, ForeignKey, String, inspect
from sqlmodel import Field


class OAuthAccount(rx.Model, table=True):
    """Generate an OAuth account model for sqlalchemy."""

    __tablename__ = "oauth_accounts"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    user_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
    )
    provider: str = Field(sa_column=Column(String, nullable=False))
    provider_uid: str = Field(sa_column=Column(String, nullable=False))
    access_token: str = Field(sa_column=Column(String, nullable=False))
    refresh_token: str | None = None
    expires_at: datetime | None = None


@rx.serializer
def serialize_oauth_account(msg: OAuthAccount) -> dict:
    """Serialize OAuth account object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
