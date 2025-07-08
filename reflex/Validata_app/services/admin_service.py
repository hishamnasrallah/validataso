import uuid  # For user_id_filter type hint
from typing import List
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select
from ..models.user import User
from ..models.survey import Survey  # Fixed typo in import


def list_users(
    db: Session, skip: int = 0, limit: int = 100, email_filter: str | None = None
) -> List[User]:
    """
    Lists users with pagination and optional email filter.
    """
    stmt = select(User)
    if email_filter:
        stmt = stmt.where(User.email.ilike(f"%{email_filter}%"))
    stmt = stmt.offset(skip).limit(limit)
    result = db.execute(stmt)
    return list(result.scalars().all())


def list_surveys(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    user_id_filter: uuid.UUID | None = None,
) -> List[Survey]:
    """
    Lists surveys with pagination and optional user_id filter.
    Eagerly loads related questions.
    """
    stmt = select(Survey).options(
        selectinload(Survey.questions)
    )  # Eager load questions
    if user_id_filter:
        stmt = stmt.where(Survey.user_id == user_id_filter)
    stmt = stmt.offset(skip).limit(limit)
    result = db.execute(stmt)
    return list(
        result.scalars().unique().all()
    )  # .unique() to handle potential duplicates from selectinload
