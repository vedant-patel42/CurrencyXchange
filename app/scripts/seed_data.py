from decimal import Decimal
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.currency import Currency
from app.models.exchange import ExchangeRate


def seed_currencies(db: Session):
    currencies = [
        Currency(code="USD", name="US Dollar", logo_url="/static/currencies/usd.png"),
        Currency(code="INR", name="Indian Rupee", logo_url="/static/currencies/inr.png"),
        Currency(code="EUR", name="Euro", logo_url="/static/currencies/eur.png"),
    ]

    for currency in currencies:
        exists = db.query(Currency).filter_by(code=currency.code).first()
        if not exists:
            db.add(currency)

    db.commit()


def seed_exchange_rates(db: Session):
    rates = [
        # USD base
        ExchangeRate(base_currency="USD", target_currency="INR", rate=Decimal("83.00")),
        ExchangeRate(base_currency="USD", target_currency="EUR", rate=Decimal("0.92")),

        # INR base
        ExchangeRate(base_currency="INR", target_currency="USD", rate=Decimal("0.012")),
        ExchangeRate(base_currency="INR", target_currency="EUR", rate=Decimal("0.011")),

        # EUR base
        ExchangeRate(base_currency="EUR", target_currency="USD", rate=Decimal("1.09")),
        ExchangeRate(base_currency="EUR", target_currency="INR", rate=Decimal("90.00")),
    ]

    for rate in rates:
        exists = (
            db.query(ExchangeRate)
            .filter_by(
                base_currency=rate.base_currency,
                target_currency=rate.target_currency,
            )
            .first()
        )
        if not exists:
            db.add(rate)

    db.commit()


def run():
    db = SessionLocal()
    try:
        seed_currencies(db)
        seed_exchange_rates(db)
        print("Seed data inserted successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    run()
