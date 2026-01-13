from sqlalchemy import Column, String
from app.core.database import Base


class Currency(Base):
    __tablename__ = "currencies"

    code = Column(String(3), primary_key=True)  # USD, INR
    name = Column(String, nullable=False)
    logo_url = Column(String, nullable=False)