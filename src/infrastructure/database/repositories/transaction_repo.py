import datetime
import uuid
from decimal import Decimal
from typing import Optional, Tuple, List

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import count

from src.domain.entities import TransactionEntity
from src.domain.enum.transaction_type import TransactionType
from src.domain.interfaces import TransactionRepositoryInterface
from src.infrastructure.database.models import TransactionTable


class PostgresTransactionRepository(TransactionRepositoryInterface):

    def __init__(self, session: AsyncSession):
        self._session = session

    def _to_entity(self, db_tx: TransactionTable) -> TransactionEntity:
        return TransactionEntity(
            id=db_tx.id,
            wallet_id=db_tx.wallet_id,
            amount=db_tx.amount,
            type=db_tx.type,
            invoice_id=db_tx.invoice_id,
            created_at=db_tx.created_at,
        )

    async def save(self, transaction: TransactionEntity)-> TransactionEntity:
        db_tx = TransactionTable(
            id=transaction.id,
            wallet_id=transaction.wallet_id,
            amount=transaction.amount,
            type=transaction.type,
            invoice_id=transaction.invoice_id,
            created_at=transaction.created_at,
        )

        self._session.add(db_tx)
        return transaction

    async def get_wallet_history(
            self,
            wallet_id: uuid.UUID,
            start_date: Optional[datetime] = None,
            end_date: Optional[datetime] = None,
            limit: int = 20, offset: int = 0) -> Tuple[List[TransactionEntity], int]:

        query=select(TransactionTable).where(TransactionTable.wallet_id == wallet_id)

        if start_date:
            query=query.where(TransactionTable.created_at>=start_date)

        if end_date:
            query=query.where(TransactionTable.created_at<=end_date)

        count_query = select(func.count()).select_from(query.subquery())
        total_count = await self._session.scalar(count_query)

        query = query.limit(limit).offset(offset)
        query = query.order_by(TransactionTable.created_at.desc())

        result = await self._session.execute(query)
        db_txs = result.scalars().all()

        return [self._to_entity(tx) for tx in db_txs], total_count

    async def get_total_turnover(self, wallet_id: uuid.UUID, tx_type: TransactionType) -> Decimal:
        query = (select(func.sum(TransactionTable.amount))
                 .where(TransactionTable.wallet_id == wallet_id,
                        TransactionTable.type == tx_type))

        result = await self._session.execute(query)
        total_sum = result.scalar()

        return Decimal(str(total_sum)) if total_sum is not None else Decimal("0.0000000")
