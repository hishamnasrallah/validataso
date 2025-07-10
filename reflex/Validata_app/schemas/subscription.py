import datetime
import uuid
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict


class SubscriptionTierEnum(str, Enum):
    free = "free"
    standard = "standard"
    pro = "pro"


class SubscriptionStatusEnum(str, Enum):
    active = "active"
    inactive = "inactive"
    pending = "pending"


class SubscriptionBase(BaseModel):
    tier: SubscriptionTierEnum
    status: SubscriptionStatusEnum
    current_period_end: datetime.datetime


class SubscriptionCreate(SubscriptionBase):
    user_id: uuid.UUID


class SubscriptionUpdate(BaseModel):
    tier: Optional[SubscriptionTierEnum] = None
    status: Optional[SubscriptionStatusEnum] = None
    current_period_end: Optional[datetime.datetime] = None


class Subscription(SubscriptionBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)
