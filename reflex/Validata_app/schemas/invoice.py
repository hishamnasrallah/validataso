import datetime
import uuid
from typing import Optional

from pydantic import BaseModel, ConfigDict


class InvoiceBase(BaseModel):
    amount_cents: int
    currency: str
    status: str
    external_ref: Optional[str] = None


class InvoiceCreate(InvoiceBase):
    subscription_id: uuid.UUID


class InvoiceUpdate(BaseModel):
    amount_cents: Optional[int] = None
    currency: Optional[str] = None
    status: Optional[str] = None
    external_ref: Optional[str] = None


class Invoice(InvoiceBase):
    id: uuid.UUID
    subscription_id: uuid.UUID
    created_at: datetime.datetime
    model_config = ConfigDict(from_attributes=True)
