from pydantic import BaseModel, Field, PostgresDsn


class PostgresSettings(BaseModel):
    USER: str
    PASSWORD: str
    HOST: str
    DB: str

    PORT: int = Field(default=5432, ge=1, le=65535)
    POOL_SIZE: int = Field(default=20, ge=5, le=100)
    MAX_OVERFLOW: int = Field(default=10, ge=0, le=50)
    POOL_RECYCLE: int = Field(default=1800, ge=60)

    @property
    def ASYNC_URL(self) -> str:
        return str(
            PostgresDsn.build(
                scheme="postgresql+asyncpg",
                username=self.USER,
                password=self.PASSWORD,
                host=self.HOST,
                port=self.PORT,
                path=self.DB,
            )
        )
