from src.app.dtos.auth import RegisterMerchantInputDTO, RegisterMerchantOutputDTO
from src.app.serveces.security import PasswordHasherInterface
from src.domain.interfaces import UnitOfWorkInterface, WalletRepositoryInterface
from src.domain.serveces.user_service import DomainUserService


class RegisterMerchantUseCase():

    def __init__(
            self,
            wallet_repo: WalletRepositoryInterface,
            user_service:DomainUserService,
            hasher: PasswordHasherInterface,
            ouw: UnitOfWorkInterface,

    )->None:

        self.wallet_repo = wallet_repo
        self.user_service=user_service
        self.hasher=hasher
        self.ouw=ouw

    async def execute(self,input_data:RegisterMerchantInputDTO) -> RegisterMerchantOutputDTO:
        hashed_password = self.hasher.hash_password(input_data.password)

        async with self.ouw:

            new_user= await self.user_service.register_new_merchant(input_data.email, hashed_password)
            await self.ouw.commit()

        return RegisterMerchantOutputDTO(
            user_id=new_user.id,
            email=new_user.email
        )

