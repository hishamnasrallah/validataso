from sqlalchemy import Column, String, DateTime, UUID, ForeignKey, Integer
from sqlalchemy.sql import func
import uuid
from ..db.session import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    subscription_id = Column(
        UUID(as_uuid=True), ForeignKey("subscriptions.id"), nullable=False
    )
    amount_cents = Column(
        Integer, nullable=False
    )  # I think it would be best if we store in cents to avoid floating-point issues
    currency = Column(String, nullable=False)  # USD, CAD, EUR, etc...
    status = Column(String, nullable=False)
    external_ref = Column(String)
