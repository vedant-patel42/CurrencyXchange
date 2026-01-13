import uuid
from sqlalchemy import Column, String, Numeric, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.core.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    from_user_id = Column(UUID(as_uuid=True), nullable=True)
    to_user_id = Column(UUID(as_uuid=True), nullable=True)

    from_currency = Column(String(3), nullable=False)
    to_currency = Column(String(3), nullable=False)

    from_amount = Column(Numeric(18, 6), nullable=False)
    to_amount = Column(Numeric(18, 6), nullable=False)

    exchange_rate = Column(Numeric(18, 6), nullable=False)
    status = Column(String, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
