import uuid
from sqlalchemy import Column, String, ForeignKey, UniqueConstraint, Numeric
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    currency_code = Column(String(3), ForeignKey("currencies.code"), nullable=False)
    balance = Column(Numeric(18, 6), nullable=False, default=0)

    __table_args__ = (
        UniqueConstraint("user_id", "currency_code", name="uq_user_currency"),
    )
