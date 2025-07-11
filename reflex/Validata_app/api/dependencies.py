from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..core import security
from ..models.user import User
from ..services import user_service
import logging

logger = logging.getLogger(__name__)

# OAuth2 scheme for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")


async def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> User:
    """Get current authenticated user from JWT token"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = security.decode_access_token(token, credentials_exception)
        email: str | None = payload.email
        if email is None:
            raise credentials_exception
    except Exception as e:
        logger.error(f"Token validation error: {str(e)}")
        raise credentials_exception

    user = user_service.get_user_by_email(db, email=email)
    if user is None:
        raise credentials_exception

    return user


async def get_current_user_websocket(websocket) -> User | None:
    """Get current user from WebSocket connection (supports anonymous access)"""
    try:
        # Try to extract token from query parameters or headers
        token = None

        # Check query parameters first
        if websocket.query_params:
            token = websocket.query_params.get("token")

        # Check headers if no token in query params
        if not token:
            auth_header = websocket.headers.get("authorization")
            if auth_header and auth_header.startswith("Bearer "):
                token = auth_header[7:]  # Remove "Bearer " prefix

        if not token:
            # Allow anonymous access
            return None

        # Validate token and get user
        try:
            payload = security.decode_access_token(token, None)
            email: str | None = payload.email
            if email is None:
                return None
        except Exception as e:
            logger.warning(f"WebSocket token validation error: {str(e)}")
            return None

        # Get database session and user
        db = next(get_db())
        try:
            user = user_service.get_user_by_email(db, email=email)
            return user
        finally:
            db.close()

    except Exception as e:
        logger.warning(f"Error getting user from WebSocket: {str(e)}")
        return None


async def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    """Get current active user (can be extended to check if user is disabled)"""
    # if current_user.disabled:
    #     raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


async def get_current_active_admin_user(current_user: User = Depends(get_current_user)) -> User:
    """Get current active admin user"""
    # Check if user has admin privileges
    # This is a simple implementation - you might want to add an is_admin field to your User model
    # For now, we'll check if the user email contains 'admin' or implement your own logic
    if not hasattr(current_user, "is_admin") or not current_user.is_admin:
        # Fallback: check if email contains admin (simple implementation)
        if "admin" not in current_user.email.lower():
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, detail="Admin access required"
            )
    return current_user
