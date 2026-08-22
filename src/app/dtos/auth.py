import uuid
from dataclasses import dataclass

@dataclass(frozen=True)
class RegisterMerchantInputDTO:
    email: str
    password: str

@dataclass(frozen=True)
class RegisterMerchantOutputDTO:
    user_id: uuid.UUID
    email: str

