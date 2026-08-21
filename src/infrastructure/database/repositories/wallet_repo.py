import uuid
from typing import Optional, List, Any, Coroutine

from dns.e164 import query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import WalletEntity
from src.domain.interfaces import WalletRepositoryInterface
from src.infrastructure.database.models import WalletTable


class PostgresWalletRepository(WalletRepositoryInterface):

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    def _to_entity(self, db_wallet:WalletTable)->WalletEntity:
        return WalletEntity(
            id=db_wallet.id,
            user_id=db_wallet.user_id,
            currency=db_wallet.currency,
            balance=db_wallet.balance,
            is_frozen=db_wallet.is_frozen,
            created_at=db_wallet.created_at,
            updated_at=db_wallet.updated_at,
        )

    async def get_by_id(self, wallet_id:uuid.UUID)->WalletEntity:
        query=select(WalletTable).where(WalletTable.id == wallet_id)
        result= await self._session.execute(query)
        db_wallet = result.scalar_one_or_none()

        return self._to_entity(db_wallet) if db_wallet else None

    async def get_by_id_for_update(self, wallet_id: uuid.UUID) -> Optional[WalletEntity]:
        query=select(WalletTable).where(WalletTable.id == wallet_id).with_for_update()
        result = await self._session.execute(query)
        db_wallet = result.scalar_one_or_none()
        return self._to_entity(db_wallet) if db_wallet else None

    async def get_merchant_wallets_list(self, user_id: uuid.UUID) -> List[WalletEntity]:
        query = select(WalletTable).where(WalletTable.user_id == user_id)
        result = await self._session.execute(query)
        db_wallets = result.scalars().all()

        return [self._to_entity(w) for w in db_wallets]

    async def save(self, wallet: WalletEntity)->WalletEntity:
        db_wallet = WalletTable(
            id=wallet.id,
            user_id=wallet.user_id,
            currency=wallet.currency,
            balance=wallet.balance,
            is_frozen=wallet.is_frozen,
            created_at=wallet.created_at,
            updated_at=wallet.updated_at,
        )

        self._session.add(db_wallet)

        return wallet

    async def update(self, wallet: WalletEntity)-> WalletEntity | None:
        query = select(WalletTable).where(WalletTable.id == wallet.id)
        result= await self._session.execute(query)
        db_wallet = result.scalar_one_or_none()

        if not db_wallet:
            return None

        db_wallet.balance = wallet.balance
        db_wallet.is_frozen = wallet.is_frozen
        db_wallet.updated_at = wallet.updated_at

        return wallet