import datetime
import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict


class OAuthAccountBase(BaseModel):
    provider: str
    provider_uid: str
    access_token: str
    refresh_token: Optional[str] = None
    expires_at: Optional[datetime.datetime] = None


class OAuthAccountCreate(OAuthAccountBase):
    user_id: uuid.UUID


class OAuthAccountUpdate(BaseModel):
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    expires_at: Optional[datetime.datetime] = None


class OAuthAccount(OAuthAccountBase):
    id: uuid.UUID
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)
