"""SQLAlchemy Model for subscriptions."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import UUID, Column, DateTime, Enum, ForeignKey, String, inspect
from sqlalchemy.sql import func
from sqlmodel import Field


class SubscriptionTierEnum(str, PyEnum):
    """Returns a subscription tier enum."""

    free = "free"
    standard = "standard"
    pro = "pro"


class SubscriptionStatusEnum(str, PyEnum):
    """Returns a subscription status enum."""

    active = "active"
    inactive = "inactive"
    pending = "pending"


class Subscription(rx.Model, table=True):
    """Create a subscription model for sqlalchemy."""

    __tablename__ = "subscriptions"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    user_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
    )
    tier: SubscriptionTierEnum = Field(
        sa_column=Column(
            Enum(SubscriptionTierEnum, name="subscription_tier"),
            nullable=False,
        ),
    )
    status: SubscriptionStatusEnum = Field(
        sa_column=Column(
            Enum(SubscriptionStatusEnum, name="subscription_status"),
            nullable=False,
        ),
    )
    current_period_end: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )


@rx.serializer
def serialize_subscription(msg: Subscription) -> dict:
    """Serialize subscription object into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
