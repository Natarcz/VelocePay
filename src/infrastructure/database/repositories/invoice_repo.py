import uuid
from typing import Optional, Tuple, List

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import InvoiceEntity
from src.domain.enum.invoice_status import InvoiceStatus
from src.domain.interfaces import InvoiceRepositoryInterface
from src.infrastructure.database.models import InvoiceTable


class PostgresInvoiceRepository(InvoiceRepositoryInterface):

    def __init__(self, session:AsyncSession):
        self._session = session

    def _to_entity(self, db_invoice: InvoiceTable) -> InvoiceEntity:
        return InvoiceEntity(
            id=db_invoice.id,
            merchant_id=db_invoice.merchant_id,
            amount=db_invoice.amount,
            currency=db_invoice.currency,
            status=db_invoice.status,
            created_at=db_invoice.created_at,
            expires_at=db_invoice.expires_at
        )

    async def get_by_id(self, invoice_id: uuid.UUID) -> Optional[InvoiceEntity]:
        query=select(InvoiceTable).where(InvoiceTable.id == invoice_id)
        result=await self._session.execute(query)
        db_invoice = result.scalar_one_or_none()

        return self._to_entity(db_invoice) if db_invoice else None


    async def save(self, invoice: InvoiceEntity) -> InvoiceEntity:
        db_invoie=InvoiceTable(
            id=invoice.id,
            merchant_id=invoice.merchant_id,
            amount=invoice.amount,
            currency=invoice.currency,
            status=invoice.status,
            created_at=invoice.created_at,
            expires_at=invoice.expires_at
        )
        self._session.add(db_invoie)
        return invoice

    async def update(self, invoice: InvoiceEntity) -> InvoiceEntity:
        query=select(InvoiceTable).where(InvoiceTable.id == invoice.id)
        result=await self._session.execute(query)
        db_invoice = result.scalar_one_or_none()

        if not db_invoice:
            raise ValueError(f"Инвойс с ID {invoice.id} не найден.")

        db_invoice.status=invoice.status
        return invoice

    async def get_merchant_invoices(
            self,
            merchant_id: uuid.UUID,
            status: Optional[InvoiceStatus] = None,
            limit: int = 20, offset: int = 0) -> Tuple[List[InvoiceEntity], int]:

        query=select(InvoiceTable).where(InvoiceTable.merchant_id == merchant_id)
        if status:
            query=query.where(InvoiceTable.status == status)

        count_query = select(func.count()).select_from(query.subquery())
        count_result = await self._session.execute(count_query)
        total_count = count_result.scalar_one()

        query = query.order_by(InvoiceTable.created_at.desc()).limit(limit).offset(offset)
        result = await self._session.execute(query)
        db_invoices= result.scalars().all()

        return [self._to_entity(inv) for inv in db_invoices], total_count






