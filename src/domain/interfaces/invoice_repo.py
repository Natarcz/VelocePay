import uuid
from abc import ABC,abstractmethod
from typing import Optional, Tuple, List


class InvoiceRepositoryInterface(ABC):

    @abstractmethod
    async def get_by_id(self,invoice_id:uuid.UUID) -> Optional[InvoiceEntity]:
        pass

    @abstractmethod
    async def save(self,invoice:InvoiceEntity) -> InvoiceEntity:
        pass

    @abstractmethod
    async def update(self,invoice:InvoiceEntity) -> InvoiceEntity:
        pass

    @abstractmethod
    async def get_merchant_invoices(
            self,
            merchant_id:uuid.UUID,
            status:Optional[InvoiceStatus]=None,
            limit:int=20,
            offset:int=0,
    ) -> Tuple[List[InvoiceEntity],int]:
        pass