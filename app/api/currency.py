from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.currency import ConvertRequest, ConvertResponse
from app.services.exchange import ExchangeService

router = APIRouter(prefix="/currency", tags=["currency"])


@router.post("/convert", response_model=ConvertResponse)
def convert_currency(
    payload: ConvertRequest,
    db: Session = Depends(get_db),
):
    try:
        converted_amount, rate = ExchangeService.convert(
            db=db,
            from_currency=payload.from_currency,
            to_currency=payload.to_currency,
            amount=payload.amount,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return ConvertResponse(
        from_currency=payload.from_currency,
        to_currency=payload.to_currency,
        amount=payload.amount,
        converted_amount=converted_amount,
        exchange_rate=rate,
    )