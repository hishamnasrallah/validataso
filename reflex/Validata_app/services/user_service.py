import uuid
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from ..models.user import User as UserModel
from ..schemas.user import UserCreate
from ..models.oauth import OAuthAccount
from ..core.security import ph


def create_user(db: Session, user: UserCreate) -> UserModel:
    """
    Creates a new user in the database.
    """
    # Validate password strength
    if len(user.password) < 8:
        raise ValueError("Password must be at least 8 characters")
    
    has_digit = any(char.isdigit() for char in user.password)
    has_alpha = any(char.isalpha() for char in user.password)
    
    if not has_digit:
        raise ValueError("Password must contain at least one digit")
    if not has_alpha:
        raise ValueError("Password must contain at least one letter")

    hashed_password = ph.hash(user.password)
    db_user = UserModel(
        id=uuid.uuid4(),
        email=user.email,
        hashed_password=hashed_password,
        role=user.role,
        created_at=datetime.now(timezone.utc),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain password against a hashed password.
    """
    try:
        ph.verify(hashed_password, plain_password)
        return True
    except Exception:  # TODO: Be more specific with Argon2 exceptions
        return False


def get_user_by_email(db: Session, email: str) -> UserModel | None:
    """
    Retrieves a user from the database by email.
    """
    return db.query(UserModel).filter(UserModel.email == email).first()


def get_or_create_oauth_user(
    db: Session,
    provider: str,
    provider_uid: str,
    email: str,
    access_token: str,
    refresh_token: str | None = None,
    expires_at: datetime | None = None,
) -> UserModel:
    """
    Retrieves an existing user or creates a new one based on OAuth provider information.
    Links OAuth account to the user.
    """
    oauth_account = (
        db.query(OAuthAccount)
        .filter_by(provider=provider, provider_uid=provider_uid)
        .first()
    )

    if oauth_account:
        # Update tokens if necessary (optional, depends on strategy)
        oauth_account.access_token = access_token
        if refresh_token:
            oauth_account.refresh_token = refresh_token
        if expires_at:
            oauth_account.expires_at = expires_at
        db.commit()
        # Need to get the user associated with this oauth_account
        # Assuming a relationship user_id on OAuthAccount model and User model has an id
        user = db.query(UserModel).filter(UserModel.id == oauth_account.user_id).first()
        if not user:
            # This case should ideally not happen if data integrity is maintained
            # Or it means the user linked to oauth account was deleted.
            # Handle by creating a new user or raising an error
            # For now, let's assume we might need to create one if user is None
            pass  # Fall through to user creation/linking logic
        else:
            return user

    # If OAuth account doesn't exist, find or create user
    user = get_user_by_email(db, email=email)

    if not user:
        # Create a new user with a random unusable password
        # UserCreate schema expects a password, role is defaulted in schema
        user_create_data = UserCreate(
            email=email, password=str(uuid.uuid4()), role="Free User"
        )
        user = create_user(db, user_create_data)

    # Create new OAuthAccount and link it to the user (either existing or newly created)
    new_oauth_account = OAuthAccount(
        user_id=user.id,  # type: ignore
        provider=provider,
        provider_uid=provider_uid,
        access_token=access_token,
        refresh_token=refresh_token,
        expires_at=expires_at,
    )
    db.add(new_oauth_account)
    db.commit()
    db.refresh(user)  # Refresh user to get any updated relationships if necessary
    return user
