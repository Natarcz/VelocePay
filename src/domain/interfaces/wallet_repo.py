import uuid
from abc import ABC,abstractmethod
from typing import Optional

class WalletRepositoryInterface(ABC):
    @abstractmethod
    async def get_by_id(self,wallet_id:uuid.UUID) -> Optional[WalletEntity]:
        pass

    @abstractmethod
    async def get_by_id_for_update(self, wallet_id: uuid.UUID) -> Optional[WalletEntity]:
        pass

    @abstractmethod
    async def get_merchant_wallet(self,wallet_id:uuid.UUID,currency:Currency) -> Optional[WalletEntity]:
        pass

    @abstractmethod
    async def get_merchant_wallets_list(self, wallet_id: uuid.UUID) -> List[WalletEntity]:
        pass

    @abstractmethod
    async def save(self,wallet:WalletEntity) -> WalletEntity:
        pass

    @abstractmethod
    async def update(self,wallet:WalletEntity) -> WalletEntity:
        pass

