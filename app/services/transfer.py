from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException

from app.models.wallet import Wallet
from app.models.transaction import Transaction
from app.services.exchange import ExchangeService


class TransferService:
    @staticmethod
    def execute(
        *,
        db: Session,
        from_user_id,
        to_user_id,
        from_currency: str,
        to_currency: str,
        amount: Decimal,
    ) -> Transaction:

        if from_user_id == to_user_id:
            raise HTTPException(status_code=400, detail="Cannot transfer to yourself")

        # 1. Lock sender wallet
        sender_wallet = (
            db.execute(
                select(Wallet)
                .where(
                    Wallet.user_id == from_user_id,
                    Wallet.currency_code == from_currency,
                )
                .with_for_update()
            )
            .scalars()
            .first()
        )

        if not sender_wallet:
            raise HTTPException(status_code=400, detail="Sender wallet not found")

        if sender_wallet.balance < amount:
            raise HTTPException(status_code=400, detail="Insufficient balance")

        # 2. Lock receiver wallet
        receiver_wallet = (
            db.execute(
                select(Wallet)
                .where(
                    Wallet.user_id == to_user_id,
                    Wallet.currency_code == to_currency,
                )
                .with_for_update()
            )
            .scalars()
            .first()
        )

        if not receiver_wallet:
            raise HTTPException(status_code=400, detail="Receiver wallet not found")

        # 3. Convert currency
        converted_amount, rate = ExchangeService.convert(
            db=db,
            from_currency=from_currency,
            to_currency=to_currency,
            amount=amount,
        )

        # 4. Create ledger entry
        tx = Transaction(
            from_user_id=from_user_id,
            to_user_id=to_user_id,
            from_currency=from_currency,
            to_currency=to_currency,
            from_amount=amount,
            to_amount=converted_amount,
            exchange_rate=rate,
            status="COMPLETED",
        )

        # 5. Update balances
        sender_wallet.balance -= amount
        receiver_wallet.balance += converted_amount

        db.add(tx)
        db.commit()
        db.refresh(tx)

        return tx