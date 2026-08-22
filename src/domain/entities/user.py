from datetime import datetime, timezone
from dataclasses import dataclass, field
import uuid

from src.domain.enum import user_role
from src.domain.enum.user_role import UserRole


@dataclass
class UserEntity:
    id:uuid.UUID
    email:str
    hashed_password:str
    is_active:bool
    role:UserRole=UserRole.MERCHANT
    created_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at:datetime=field(default_factory=lambda: datetime.now(timezone.utc))

    def deactivate(self):
        self.is_active = False
        self.updated_at = datetime.now(timezone.utc)

    def activate(self):
        self.is_active = True
        self.updated_at = datetime.now(timezone.utc)

    @classmethod
    def create(cls,email:str,hashed_password:str,role:UserRole)->"UserEntity":
        return cls(
            id=uuid.uuid4(),
            email=email,
            hashed_password=hashed_password,
            role=role,
            created_at=datetime.now(timezone.utc),
        )