from decimal import Decimal
from sqlalchemy.orm import Session

from app.models.exchange import ExchangeRate


class ExchangeService:
    @staticmethod
    def convert(
        *,
        db: Session,
        from_currency: str,
        to_currency: str,
        amount: Decimal,
    ) -> tuple[Decimal, Decimal]:
        if from_currency == to_currency:
            return amount, Decimal("1")

        rate_row = (
            db.query(ExchangeRate)
            .filter(
                ExchangeRate.base_currency == from_currency,
                ExchangeRate.target_currency == to_currency,
            )
            .first()
        )

        if not rate_row:
            raise ValueError("Exchange rate not available")

        converted_amount = (amount * rate_row.rate).quantize(Decimal("0.000001"))
        return converted_amount, rate_row.rate