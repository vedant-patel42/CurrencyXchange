from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.schemas.transfer import TransferRequest, TransferResponse
from app.services.transfer import TransferService

router = APIRouter(prefix="/transfer", tags=["transfer"])


@router.post("", response_model=TransferResponse)
def transfer_money(
    payload: TransferRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    tx = TransferService.execute(
        db=db,
        from_user_id=user.id,
        to_user_id=payload.to_user_id,
        from_currency=payload.from_currency,
        to_currency=payload.to_currency,
        amount=payload.amount,
    )

    return TransferResponse(
        transaction_id=tx.id,
        from_amount=tx.from_amount,
        to_amount=tx.to_amount,
        exchange_rate=tx.exchange_rate,
    )