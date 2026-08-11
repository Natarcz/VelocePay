from abc import ABC,abstractmethod

from src.domain.interfaces import (InvoiceRepositoryInterface,
                                   WalletRepositoryInterface,
                                   UserRepositoryInterface,
                                   TransactionRepositoryInterface)


class UnitOfWorkInterface(ABC):

    users:UserRepositoryInterface
    invoices:InvoiceRepositoryInterface
    transactions:TransactionRepositoryInterface
    wallets:WalletRepositoryInterface

    async def __aenter__(self) -> 'UnitOfWorkInterface':
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        if exc_type is not None:
            await self.rollback()
        else:
            await self.commit()

    @abstractmethod
    async def commit(self) -> None:
        pass

    @abstractmethod
    async def rollback(self) -> None:
        pass
