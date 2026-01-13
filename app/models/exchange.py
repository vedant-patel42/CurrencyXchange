from sqlalchemy import Column, String, Numeric, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class ExchangeRate(Base):
    __tablename__ = "exchange_rates"

    base_currency = Column(String(3), primary_key=True)
    target_currency = Column(String(3), primary_key=True)
    rate = Column(Numeric(18, 6), nullable=False)

    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
