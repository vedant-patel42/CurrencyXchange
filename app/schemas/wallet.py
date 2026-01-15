from decimal import Decimal
from pydantic import BaseModel
from uuid import UUID


class WalletCreateRequest(BaseModel):
    currency_code: str


class WalletResponse(BaseModel):
    id: UUID
    currency_code: str
    balance: Decimal

    class Config:
        orm_mode = True