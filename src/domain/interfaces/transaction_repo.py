import datetime
import uuid
from abc import ABC,abstractmethod
from decimal import Decimal
from typing import Optional, Tuple, List

from src.domain.entities import TransactionEntity
from src.domain.enum.transaction_type import TransactionType


class TransactionRepositoryInterface(ABC):

    @abstractmethod
    async def save(self,transaction: TransactionEntity) -> TransactionEntity:
        pass

    @abstractmethod
    async def get_wallet_history(
            self,
            wallet_id:uuid.UUID,
            start_date:Optional[datetime]=None,
            end_date:Optional[datetime]=None,
            limit:int=20,
            offset:int=0
    ) -> Tuple[List[TransactionEntity],int]:
        pass

    @abstractmethod
    async def get_total_turnover(
            self,
            wallet_id:uuid.UUID,
            tx_type: TransactionType
    ) -> Decimal:
        pass