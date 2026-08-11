from dataclasses import dataclass, field
import uuid
from datetime import datetime, timezone
from decimal import Decimal

from src.domain.enum.currency import Currency


@dataclass
class WalletEntity:
    id:uuid.UUID
    user_id:uuid.UUID
    currency:Currency
    balance:Decimal=field(default=Decimal("0.00000000"))
    is_frozen:bool=False
    created_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc))

    def deposit(self,amount:Decimal=Decimal) ->None:
        if self.is_frozen:
            raise WalletFrozenError(f"Запрос отклонен: кошелек {self.id} заморожен.")
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть строго больше нуля.")

        self.balance += amount
        self.updated_at=datetime.now(timezone.utc)
