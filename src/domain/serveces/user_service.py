from src.domain.entities import UserEntity
from src.domain.enum.user_role import UserRole
from src.domain.interfaces import UserRepositoryInterface


class DomainUserService:

    def __init__(self,user_repo:UserRepositoryInterface):
        self.__user_repo = user_repo

    async def register_new_merchant(self,email:str, hashed_password:str) -> UserEntity:
        existing_user = await self.__user_repo.get_by_email(email)
        if existing_user:
            raise ValueError(f"User with email {email} already exists")

        return UserEntity.create(
            email=email,
            hashed_password=hashed_password,
            role=UserRole.MERCHANT
        )