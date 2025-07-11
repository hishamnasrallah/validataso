"""Add analytics export table.

Revision ID: 002
Revises: 001
Create Date: 2024-01-15 12:00:00.000000

"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = "002"
down_revision = "001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create analytics_exports table
    op.create_table(
        "analytics_exports",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("survey_id", sa.UUID(), nullable=False),
        sa.Column("export_type", sa.String(), nullable=False),
        sa.Column("format", sa.String(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("download_url", sa.Text(), nullable=True),
        sa.Column("file_path", sa.Text(), nullable=True),
        sa.Column("file_size", sa.String(), nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("export_config", postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=True
        ),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
        ),
        sa.ForeignKeyConstraint(
            ["survey_id"],
            ["surveys.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    # Create indexes for better performance
    op.create_index(
        op.f("ix_analytics_exports_user_id"), "analytics_exports", ["user_id"], unique=False
    )
    op.create_index(
        op.f("ix_analytics_exports_survey_id"), "analytics_exports", ["survey_id"], unique=False
    )
    op.create_index(
        op.f("ix_analytics_exports_status"), "analytics_exports", ["status"], unique=False
    )
    op.create_index(
        op.f("ix_analytics_exports_created_at"), "analytics_exports", ["created_at"], unique=False
    )


def downgrade() -> None:
    # Drop indexes
    op.drop_index(op.f("ix_analytics_exports_created_at"), table_name="analytics_exports")
    op.drop_index(op.f("ix_analytics_exports_status"), table_name="analytics_exports")
    op.drop_index(op.f("ix_analytics_exports_survey_id"), table_name="analytics_exports")
    op.drop_index(op.f("ix_analytics_exports_user_id"), table_name="analytics_exports")

    # Drop table
    op.drop_table("analytics_exports")
