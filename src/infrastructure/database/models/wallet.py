import uuid
from decimal import Decimal

from sqlalchemy import ForeignKey, Enum, Numeric, Boolean
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column

from src.domain.enum.currency import Currency
from src.infrastructure.database.base import Base


class WalletTable(Base):
    user_id: Mapped[uuid.UUID]=(
        mapped_column(ForeignKey('UserTable', ondelete='CASCADE'),
        index=True,
        nullable=False))
    currency:Mapped[Currency]=mapped_column(Enum(Currency,native_enum=True))
    balance:Mapped[Decimal]=mapped_column(Numeric(precision=18, scale=8),
        default=Decimal("0.00000000"),
        nullable=False)
    is_frozen=mapped_column(Boolean,default=False,nullable=False)
    user: Mapped["UserTable"]= relationship(back_populates="wallets")
    transaction: Mapped["TransactionTable"]= relationship(back_populates="wallet",cascade="all, delete-orphan")
