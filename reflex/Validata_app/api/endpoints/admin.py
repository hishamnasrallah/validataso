import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ...db.session import get_db
from ..dependencies import get_current_active_admin_user
from ...models.user import User as UserModel  # For dependency type hint
from ...schemas.user import User as UserSchema
from ...schemas.survey import Survey as SurveySchema
from ...services import admin_service

router = APIRouter()


@router.get(
    "/users/",
    response_model=List[UserSchema],
    dependencies=[Depends(get_current_active_admin_user)],  # Protect endpoint
)
def get_users_list(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    email_filter: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    # current_admin: UserModel = Depends(get_current_active_admin_user) # Dependency already applied
):
    """
    Retrieve a list of users. Admin access required.
    """
    users = admin_service.list_users(
        db=db, skip=skip, limit=limit, email_filter=email_filter
    )
    return users


@router.get(
    "/surveys/",
    response_model=List[SurveySchema],
    dependencies=[Depends(get_current_active_admin_user)],  # Protect endpoint
)
def get_surveys_list(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    user_id_filter: Optional[uuid.UUID] = Query(None),
    db: Session = Depends(get_db),
    # current_admin: UserModel = Depends(get_current_active_admin_user) # Dependency already applied
):
    """
    Retrieve a list of surveys. Admin access required.
    Includes survey questions.
    """
    surveys = admin_service.list_surveys(
        db=db, skip=skip, limit=limit, user_id_filter=user_id_filter
    )
    return surveys
