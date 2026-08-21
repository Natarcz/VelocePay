from typing import List

from sqlalchemy import String, Boolean, Enum

from src.domain.enum.user_role import UserRole
from src.infrastructure.database.base import Base
from sqlalchemy.orm import Mapped, mapped_column,relationship


class UserTable(Base):
    email: Mapped[str] = mapped_column(String(255), unic=True ,index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[str] = mapped_column(Boolean, default=True, nullable=False)
    role: Mapped[str] = mapped_column(Enum(UserRole,native_enum=True), default=UserRole.MERCHANT)
    wallets: Mapped[List["WalletTable"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    invoices: Mapped[List["InvoiceTable"]] = relationship(back_populates="merchant", cascade="all, delete-orphan")