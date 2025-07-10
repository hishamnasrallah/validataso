"""SQL Alchemy Model for event logs."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import JSON, UUID, Column, DateTime, Enum, inspect
from sqlalchemy.sql import func
from sqlmodel import Field


class EventTypeEnum(str, PyEnum):
    """Returns an event type enum."""

    user_login = "user_login"
    survey_created = "survey_created"


class EventLog(rx.Model, table=True):
    """Generate an event log model for sqlalchemy."""

    __tablename__ = "event_logs"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    event_type: EventTypeEnum = Field(
        sa_column=Column(
            Enum(EventTypeEnum, name="event_type_enum", native_enum=False),
            nullable=False,
        ),
    )
    payload: list[str] = Field(
        default_factory=list,
        sa_column=Column(JSON, nullable=False, default=list),
    )
    occurred_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )


@rx.serializer
def serialize_event_log(msg: EventLog) -> dict:
    """Serialize event log into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
