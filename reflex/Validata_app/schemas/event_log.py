import datetime
import uuid
from enum import Enum
from typing import List

from pydantic import BaseModel, ConfigDict


class EventTypeEnum(str, Enum):
    user_login = "user_login"
    survey_created = "survey_created"


class EventLogBase(BaseModel):
    event_type: EventTypeEnum
    payload: List[str] = []


class EventLogCreate(EventLogBase):
    pass


class EventLog(EventLogBase):
    id: uuid.UUID
    occurred_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)
