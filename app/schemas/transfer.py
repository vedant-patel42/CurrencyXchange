from decimal import Decimal
from pydantic import BaseModel, Field
from uuid import UUID


class TransferRequest(BaseModel):
    to_user_id: UUID
    from_currency: str = Field(..., min_length=3, max_length=3)
    to_currency: str = Field(..., min_length=3, max_length=3)
    amount: Decimal = Field(..., gt=0)


class TransferResponse(BaseModel):
    transaction_id: UUID
    from_amount: Decimal
    to_amount: Decimal
    exchange_rate: Decimal