from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.wallet import Wallet
from app.models.currency import Currency
from app.schemas.wallet import WalletCreateRequest, WalletResponse

router = APIRouter(prefix="/wallets", tags=["wallets"])

@router.post("", response_model=WalletResponse)
def create_wallet(
    payload: WalletCreateRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    currency = db.query(Currency).filter_by(code=payload.currency_code).first()
    if not currency:
        raise HTTPException(status_code=400, detail="Invalid currency")

    existing = (
        db.query(Wallet)
        .filter_by(user_id=user.id, currency_code=payload.currency_code)
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Wallet already exists")

    wallet = Wallet(
        user_id=user.id,
        currency_code=payload.currency_code,
        balance=0,
    )
    db.add(wallet)
    db.commit()
    db.refresh(wallet)

    return wallet

@router.get("", response_model=list[WalletResponse])
def list_wallets(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    wallets = db.query(Wallet).filter_by(user_id=user.id).all()
    return wallets