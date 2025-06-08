from sqlalchemy import Column, String, DateTime, UUID, ForeignKey, Enum
from sqlalchemy.sql import func
import uuid
from ..db.session import Base


class Subscription(Base):
    __tablename__ = "subscriptions"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    tier = Column(
        Enum("free", "standard", "pro", name="subscription_tier"), nullable=False
    )
    status = Column(
        Enum("active", "inactive", "pending", name="subscription_status"),
        nullable=False,
    )
    current_period_end = Column(DateTime(timezone=True), nullable=False)
