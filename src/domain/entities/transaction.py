import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal

from src.domain.enum.transaction_type import TransactionType


@dataclass
class TransactionEntity:
    id: uuid.UUID
    wallet_id: uuid.UUID
    amount: Decimal
    type: TransactionType| None = None
    invoice_id:uuid.UUID
    created_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:

        if self.amount == Decimal("0"):
            raise ValueError("Сумма транзакции не может быть нулевой.")

        if self.type in (TransactionType.WITHDRAW, TransactionType.FEE) and self.amount > 0:
            raise ValueError(f"Для типа транзакции '{self.type}' сумма должна быть отрицательной.")
        if self.type in (TransactionType.DEPOSIT, TransactionType.PAYMENT) and self.amount < 0:
            raise ValueError(f"Для типа транзакции '{self.type}' сумма должна быть положительной.")


