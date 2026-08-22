import uuid
from abc import ABC,abstractmethod
from typing import Optional

from src.domain.entities import UserEntity


class UserRepositoryInterface(ABC):

    @abstractmethod
    async def get_by_id(self,user_id: uuid.UUID) -> Optional[UserEntity]:
        pass

    @abstractmethod
    async def get_by_email(self,user_email:str) -> Optional[UserEntity]:
        pass

    @abstractmethod
    async def create_user(self,user:UserEntity) -> UserEntity:
        pass

    @abstractmethod
    async def update_user(self,user:UserEntity)-> UserEntity:
        pass



