import os
from functools import lru_cache
from pathlib import Path
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from src.config.app_config import AppSettings
from src.config.database import PostgresSettings
from src.config.redis_config import RedisSettings, CelerySettings

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):

    _env_file: str = ".env.test" if os.getenv("APP__ENVIRONMENT") == "test" else ".env"

    model_config = SettingsConfigDict(
        env_file=_env_file,
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )

    app: AppSettings = Field(default_factory=AppSettings)
    postgres: PostgresSettings
    redis: RedisSettings = Field(default_factory=RedisSettings)
    celery: CelerySettings = Field(default_factory=CelerySettings)

    @field_validator("postgres")
    @classmethod
    def validate_production_db(cls, v: PostgresSettings, info) -> PostgresSettings:
        env = os.getenv("APP__ENVIRONMENT", "development")
        if env == "production" and v.HOST in ("localhost", "127.0.0.1"):
            raise ValueError("Критическая ошибка: На Production окружении нельзя использовать localhost для БД!")
        return v


@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
