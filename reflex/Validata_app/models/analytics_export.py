"""SQLAlchemy Model for analytics exports."""

import uuid
from datetime import datetime
from enum import Enum as PyEnum

import reflex as rx
from sqlalchemy import (
    JSON,
    UUID,
    Column,
    DateTime,
    ForeignKey,
    String,
    Text,
    inspect,
)
from sqlalchemy.sql import func
from sqlmodel import Field


class ExportStatusEnum(str, PyEnum):
    """Returns an export status enum."""

    processing = "processing"
    completed = "completed"
    failed = "failed"


class ExportFormatEnum(str, PyEnum):
    """Returns an export format enum."""

    json = "json"
    csv = "csv"
    pdf = "pdf"


class AnalyticsExport(rx.Model, table=True):
    """Create an analytics export model for sqlalchemy."""

    __tablename__ = "analytics_exports"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True),
    )
    user_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False),
    )
    survey_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("surveys.id"), nullable=False),
    )
    export_type: str = Field(
        sa_column=Column(String, nullable=False)
    )  # overview, trends, questions, demographics
    format: ExportFormatEnum = Field(
        default=ExportFormatEnum.json,
        sa_column=Column(String, nullable=False),
    )
    status: ExportStatusEnum = Field(
        default=ExportStatusEnum.processing,
        sa_column=Column(String, nullable=False),
    )
    download_url: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    file_path: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    file_size: int | None = Field(default=None, sa_column=Column(String, nullable=True))
    error_message: str | None = Field(default=None, sa_column=Column(Text, nullable=True))
    export_config: dict | None = Field(
        default=None, sa_column=Column(JSON, nullable=True)
    )  # Date ranges, filters, etc.
    created_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), server_default=func.now()),
    )
    completed_at: datetime | None = Field(
        default=None, sa_column=Column(DateTime(timezone=True), nullable=True)
    )
    expires_at: datetime | None = Field(
        default=None, sa_column=Column(DateTime(timezone=True), nullable=True)
    )


def serialize_analytics_export(export: AnalyticsExport) -> dict:
    """Serialize analytics export for JSON response."""
    return {
        "id": str(export.id),
        "user_id": str(export.user_id),
        "survey_id": str(export.survey_id),
        "export_type": export.export_type,
        "format": export.format,
        "status": export.status,
        "download_url": export.download_url,
        "file_size": export.file_size,
        "error_message": export.error_message,
        "created_at": export.created_at.isoformat() if export.created_at else None,
        "completed_at": export.completed_at.isoformat() if export.completed_at else None,
        "expires_at": export.expires_at.isoformat() if export.expires_at else None,
    }
