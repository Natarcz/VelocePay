import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from decimal import Decimal

from src.domain.enum.currency import Currency
from src.domain.enum.invoice_status import InvoiceStatus


@dataclass
class InvoiceEntity:
    id:uuid.UUID
    merchant_id:uuid.UUID
    amount:Decimal
    currency:Currency
    status:InvoiceStatus = InvoiceStatus.PENDING
    created_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc))
    expires_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc) + timedelta(minutes=15))

    @property
    def is_expired(self)-> bool:
        return datetime.now(timezone.utc) > self.expires_at

    def complete_payment(self) -> None:

        if self.status != InvoiceStatus.PENDING:
            raise ValueError(f"Нельзя оплатить инвойс в статусе: {self.status}")
        if self.is_expired:
            self.status = InvoiceStatus.EXPIRED
            raise InvoiceExpiredError("Время действия счета истекло. Оплата заблокирована.")

        self.status = InvoiceStatus.PAID

    def mark_as_failed(self) -> None:
        if self.status == InvoiceStatus.PENDING:
            self.status = InvoiceStatus.FAILED
