"""SQLAlchemy Model for invoices."""

import uuid
from datetime import datetime

import reflex as rx
from sqlalchemy import UUID, Column, DateTime, ForeignKey, Integer, String, inspect
from sqlalchemy.sql import func
from sqlmodel import Field


class Invoice(rx.Model, table=True):
    """Create an invoice model for sqlalchemy."""

    __tablename__ = "invoices"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    subscription_id: uuid.UUID = Field(
        sa_column=Column(
            UUID(as_uuid=True),
            ForeignKey("subscriptions.id"),
            nullable=False,
        ),
    )
    amount_cents: int = Field(sa_column=Column(Integer, nullable=False))
    currency: str = Field(sa_column=Column(String, nullable=False))
    status: str = Field(sa_column=Column(String, nullable=False))
    external_ref: str | None = None
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )


@rx.serializer
def serialize_invoice(msg: Invoice) -> dict:
    """Serialize invoice object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
