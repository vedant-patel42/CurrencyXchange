from decimal import Decimal
from fastapi.testclient import TestClient
from uuid import uuid4

from app.main import app
from app.models.user import User
from app.models.wallet import Wallet
from app.models.transaction import Transaction
from app.core.security import hash_password

client = TestClient(app)


def test_atomic_transfer(db_session):
    # 1. Create users
    sender = User(
        email="sender@test.com",
        password_hash=hash_password("password"),
    )
    receiver = User(
        email="receiver@test.com",
        password_hash=hash_password("password"),
    )
    db_session.add_all([sender, receiver])
    db_session.commit()
    db_session.refresh(sender)
    db_session.refresh(receiver)

    # 2. Create wallets
    sender_wallet = Wallet(
        user_id=sender.id,
        currency_code="USD",
        balance=Decimal("100"),
    )
    receiver_wallet = Wallet(
        user_id=receiver.id,
        currency_code="INR",
        balance=Decimal("0"),
    )
    db_session.add_all([sender_wallet, receiver_wallet])
    db_session.commit()

    # 3. Login sender
    response = client.post(
        "/auth/login",
        data={"username": sender.email, "password": "password"},
    )
    token = response.json()["access_token"]

    # 4. Transfer money
    response = client.post(
        "/transfer",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "to_user_id": str(receiver.id),
            "from_currency": "USD",
            "to_currency": "INR",
            "amount": 10,
        },
    )

    assert response.status_code == 200

    # 5. Assert balances
    db_session.refresh(sender_wallet)
    db_session.refresh(receiver_wallet)

    assert sender_wallet.balance == Decimal("90")
    assert receiver_wallet.balance > Decimal("0")

    # 6. Assert ledger entry
    tx = db_session.query(Transaction).first()
    assert tx is not None
    assert tx.from_amount == Decimal("10")
    assert tx.from_currency == "USD"
    assert tx.to_currency == "INR"