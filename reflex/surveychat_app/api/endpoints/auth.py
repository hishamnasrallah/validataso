from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ...db.session import get_db
from ...schemas.user import UserCreate, User as UserSchema  # Renamed to avoid clash
from ...schemas.auth import Token
from ...services import user_service
from ..dependencies import get_current_user
from ...models.user import User as UserModel  # Renamed to avoid clash
from ...core import security
from ...core.oauth import oauth  # Import oauth object
from starlette.requests import Request  # For OAuth
from ...core.config import settings  # For redirect URI
from datetime import datetime, timezone  # For expires_at
import urllib.parse

router = APIRouter()


@router.post(
    "/users/",
    response_model=UserSchema,
    status_code=status.HTTP_201_CREATED,
    tags=["auth"],
)  # Changed User to UserSchema
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    """
    db_user = user_service.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    
    try:
        created_user = user_service.create_user(db=db, user=user)
        return created_user
    except ValueError as e:
        # Handle password validation errors
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e),
        )


@router.post("/token", response_model=Token, tags=["auth"])
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    """
    Login user and return access and refresh tokens.
    """
    user = user_service.get_user_by_email(db, email=form_data.username)
    if not user or not user_service.verify_password(
        form_data.password, user.hashed_password
    ):  # Assuming user model has hashed_password
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = security.create_access_token(data={"sub": user.email})
    refresh_token = security.create_refresh_token(data={"sub": user.email})

    return Token(
        access_token=access_token, refresh_token=refresh_token, token_type="bearer"
    )


@router.get(
    "/users/me", response_model=UserSchema, tags=["users"]
)  # Changed tag to users
async def read_users_me(current_user: UserModel = Depends(get_current_user)):
    """
    Get current logged-in user.
    """
    return current_user


@router.get("/google/login", tags=["oauth", "google"])
async def google_login(request: Request):
    """
    Redirect user to Google for authentication.
    """
    # redirect_uri = str(request.url_for('google_callback')) # Alternative way
    redirect_uri = settings.GOOGLE_REDIRECT_URI
    return await oauth.google.authorize_redirect(request, redirect_uri)


@router.get("/google/callback", tags=["oauth", "google"])
async def google_callback(request: Request, db: Session = Depends(get_db)):
    """
    Process Google OAuth callback and redirect to frontend with tokens.
    """
    try:
        token_data = await oauth.google.authorize_access_token(request)
    except Exception as e:
        # Redirect to frontend with error
        frontend_url = "http://137.184.43.233:8000/?auth_error=auth_failed"
        return RedirectResponse(url=frontend_url)

    if not token_data:
        # Redirect to frontend with error
        frontend_url = "http://137.184.43.233:8000/?auth_error=no_token"
        return RedirectResponse(url=frontend_url)

    user_info = token_data.get("userinfo")
    if not user_info or not user_info.get("sub") or not user_info.get("email"):
        # Redirect to frontend with error
        frontend_url = "http://137.184.43.233:8000/?auth_error=invalid_user"
        return RedirectResponse(url=frontend_url)

    expires_at_timestamp = token_data.get("expires_at")
    oauth_expires_at = None
    if expires_at_timestamp:
        oauth_expires_at = datetime.fromtimestamp(expires_at_timestamp, timezone.utc)

    db_user = user_service.get_or_create_oauth_user(
        db=db,
        provider="google",
        provider_uid=user_info["sub"],
        email=user_info["email"],
        access_token=token_data["access_token"],
        refresh_token=token_data.get("refresh_token"),
        expires_at=oauth_expires_at,
    )

    if not db_user:
        # Redirect to frontend with error
        frontend_url = "http://137.184.43.233:8000/?auth_error=user_creation_failed"
        return RedirectResponse(url=frontend_url)

    # Create internal JWT tokens for the user
    app_access_token = security.create_access_token(data={"sub": db_user.email})
    app_refresh_token = security.create_refresh_token(data={"sub": db_user.email})

    # Redirect to frontend with tokens as URL parameters (or consider setting HTTP-only cookies)
    # URL encode the tokens to ensure they're properly formatted
    encoded_access_token = urllib.parse.quote(app_access_token)
    encoded_refresh_token = urllib.parse.quote(app_refresh_token)
    
    frontend_url = f"http://137.184.43.233:8000/?access_token={encoded_access_token}&refresh_token={encoded_refresh_token}&token_type=bearer&auth_success=true"
    return RedirectResponse(url=frontend_url)


@router.get("/google/callback/json", response_model=Token, tags=["oauth", "google"])
async def google_callback_json(request: Request, db: Session = Depends(get_db)):
    """
    Process Google OAuth callback and return JWT tokens as JSON (for API clients).
    """
    try:
        token_data = await oauth.google.authorize_access_token(request)
    except Exception as e:
        # Log the error e for debugging
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not authorize Google access: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not authorize Google access (no token data)",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_info = token_data.get("userinfo")
    if not user_info or not user_info.get("sub") or not user_info.get("email"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user info from Google",
        )

    expires_at_timestamp = token_data.get("expires_at")
    oauth_expires_at = None
    if expires_at_timestamp:
        oauth_expires_at = datetime.fromtimestamp(expires_at_timestamp, timezone.utc)

    db_user = user_service.get_or_create_oauth_user(
        db=db,
        provider="google",
        provider_uid=user_info["sub"],
        email=user_info["email"],
        access_token=token_data["access_token"],
        refresh_token=token_data.get("refresh_token"),
        expires_at=oauth_expires_at,
    )

    if not db_user:  # Should not happen if get_or_create_oauth_user is correct
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not create or retrieve user after OAuth.",
        )

    # Create internal JWT tokens for the user
    app_access_token = security.create_access_token(data={"sub": db_user.email})
    app_refresh_token = security.create_refresh_token(data={"sub": db_user.email})

    return Token(
        access_token=app_access_token,
        refresh_token=app_refresh_token,
        token_type="bearer",
    )
