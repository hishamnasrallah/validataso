import datetime
import uuid
from pydantic import BaseModel, EmailStr, ConfigDict


class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str
    role: str = "Free User"


class User(UserBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: uuid.UUID
    role: str
    created_at: datetime.datetime
