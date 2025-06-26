"""SQL Alchemy Model for event logs."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import JSON, UUID, Column, DateTime, Enum, inspect
from sqlalchemy.sql import func

from surveychat_app.db.session import Base


class EventTypeEnum(str, PyEnum):
    """Returns an event type enum."""

    user_login = "user_login"
    survey_created = "survey_created"


class EventLog(Base):
    """Generate an event log model for sqlalchemy."""

    __tablename__ = "event_logs"

    id: uuid.UUID = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    event_type: EventTypeEnum = Column(
        Enum(EventTypeEnum, name="event_type_enum", native_enum=False),
        nullable=False,
    )
    payload: list[str] = Column(JSON, nullable=False, default=list)
    occurred_at: datetime = Column(DateTime(timezone=True), server_default=func.now())


@rx.serializer
def serialize_event_log(msg: EventLog) -> dict:
    """Serialize event log into a JSON-safe dict that Reflex can consume."""
    return {c.key: getattr(msg, c.key) for c in inspect(msg).mapper.column_attrs}
