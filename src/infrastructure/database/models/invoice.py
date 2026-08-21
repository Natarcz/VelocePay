import uuid
from decimal import Decimal
from typing import List

from django.db.models import ForeignKey
from sqlalchemy import Numeric, Enum
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column

from src.domain.enum.currency import Currency
from src.domain.enum.invoice_status import InvoiceStatus
from src.infrastructure.database.base import Base
from src.infrastructure.database.models.user import UserTable


class InvoiceTable(Base):

    merchant_id:Mapped[uuid.UUID]= mapped_column(
        ForeignKey("users.id"),
        ondelete="CASCADE",
        index=True,
        nullable=False)

    amount:Mapped[Decimal]=mapped_column(
        Numeric(precision=18,scale=8),
        nullable=False)

    currency:Mapped[Currency]=mapped_column(
        Enum(Currency),
        native_enum=True,
        nullble=False)

    status:Mapped[InvoiceStatus]=mapped_column(
        Enum(InvoiceStatus),
        default=InvoiceStatus.PENDING,index=True,nullable=False)

    expires_at:Mapped[Base.created_at]=mapped_column(nullble=False)
    merchant:Mapped["UserTable"]=relationship(back_populates="invoices")
    transactions:Mapped[List["TransactionTable"]]=relationship(back_populates="invoice")