"""add_missing_survey_columns

Revision ID: a296d4505799
Revises: 9565a8dac895
Create Date: 2025-07-11 15:45:59.384543

"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = "a296d4505799"
down_revision = "9565a8dac895"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add missing columns to surveys table
    op.add_column(
        "surveys", sa.Column("title", sa.String(), nullable=True, server_default="Untitled Survey")
    )
    op.add_column("surveys", sa.Column("description", sa.Text(), nullable=True))
    op.add_column("surveys", sa.Column("welcome_title", sa.String(), nullable=True))
    op.add_column("surveys", sa.Column("welcome_message", sa.Text(), nullable=True))
    op.add_column("surveys", sa.Column("thank_you_message", sa.Text(), nullable=True))
    op.add_column("surveys", sa.Column("topic", sa.String(), nullable=True))
    op.add_column(
        "surveys", sa.Column("is_published", sa.Boolean(), nullable=True, server_default="false")
    )
    op.add_column(
        "surveys", sa.Column("questions", postgresql.JSON(astext_type=sa.Text()), nullable=True)
    )
    op.add_column(
        "surveys",
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), nullable=True, server_default=sa.text("now()")
        ),
    )


def downgrade() -> None:
    # Remove the columns in reverse order
    op.drop_column("surveys", "updated_at")
    op.drop_column("surveys", "questions")
    op.drop_column("surveys", "is_published")
    op.drop_column("surveys", "topic")
    op.drop_column("surveys", "thank_you_message")
    op.drop_column("surveys", "welcome_message")
    op.drop_column("surveys", "welcome_title")
    op.drop_column("surveys", "description")
    op.drop_column("surveys", "title")
