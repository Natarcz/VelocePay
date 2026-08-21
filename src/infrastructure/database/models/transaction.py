import uuid
from decimal import Decimal
from typing import Optional

from django.db.models import ForeignKey
from sqlalchemy import Numeric, Enum
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column

from src.domain.enum.transaction_type import TransactionType
from src.infrastructure.database.base import Base
from src.infrastructure.database.models.wallet import WalletTable


class TransactionTable(Base):
     wallet_id:Mapped[uuid.UUID]=mapped_column(
         ForeignKey('wallets.id', ondelete='CASCADE'),
         index=True,
         nullable=False)

     invoice_id:Mapped[uuid.UUID]=mapped_column(
         ForeignKey("invoices.id", ondelete="SET NULL"),
         index=True,
         nullable=False)

     amount:Mapped[Decimal]=mapped_column(
         Numeric(precision=18, scale=8),
         nullable=False)

     type:Mapped[TransactionType]=mapped_column(
         Enum(TransactionType,native_enum=False),
         nullable=False)

     wallet:Mapped["WalletTable"]=relationship(back_populates="transactions")
     invoice:Mapped[Optional["InvoiceTable"]]=relationship(back_populates="transactions")