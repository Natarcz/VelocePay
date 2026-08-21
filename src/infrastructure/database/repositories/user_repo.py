import uuid
from typing import Optional, Any, Coroutine

from django.db.models.expressions import result
from django.forms import Select
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import UserEntity
from src.domain.interfaces import UserRepositoryInterface
from src.infrastructure.database.models import UserTable


class PostgresUserRepository(UserRepositoryInterface):

    def __init__(self, session: AsyncSession)-> None:
        self._session = session

    def _to_entity(self, db_user: UserTable) -> UserEntity:
        return UserEntity(
            id=db_user.id,
            email=db_user.email,
            hashed_password=db_user.hashed_password,
            is_active=db_user.is_active,
            role=db_user.role,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at,
        )
    async def get_by_id(self, user_id: uuid.UUID) -> Optional[UserEntity]:
        query=select(UserTable).where(UserTable.id == user_id)
        result = await self._session.execute(query)
        db_user=result.scalar_one_or_none()

        return self._to_entity(db_user) if db_user else None

    async def get_by_email(self, email: str) -> Optional[UserEntity]:
        query=select(UserTable).where(UserTable.email == email)
        result = await self._session.execute(query)
        db_user=result.scalar_one_or_none()

        return self._to_entity(db_user) if db_user else None

    async def save(self, user: UserEntity) -> UserEntity:
        db_user = UserTable(
            id=user.id,
            email=user.email,
            hashed_password=user.hashed_password,
            is_active=user.is_active,
            role=user.role,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

        self._session.add(db_user)

        return user

    async def update(self, user: UserEntity) -> UserEntity | None:
        query = select(UserTable).where(UserTable.id == user.id)
        result = await self._session.execute(query)
        db_user = result.scalar_one_or_none()

        if not db_user:
            return None

        db_user.email = user.email
        db_user.hashed_password = user.hashed_password
        db_user.is_active = user.is_active
        db_user.role = user.role
        db_user.updated_at = user.updated_at

        return user