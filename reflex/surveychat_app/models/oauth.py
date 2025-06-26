"""SQLAlchemy Model for OAuth accounts."""

import uuid

from sqlalchemy import UUID, Column, DateTime, ForeignKey, String

from surveychat_app.db.session import Base


class OAuthAccount(Base):
    """Generate an OAuth account model for sqlalchemy."""

    __tablename__ = "oauth_accounts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    provider = Column(String, nullable=False)  # this would be like google, github, microsoft, etc..
    provider_uid = Column(String, nullable=False)
    access_token = Column(String, nullable=False)
    refresh_token = Column(String, nullable=True)
    expires_at = Column(DateTime(timezone=True))
