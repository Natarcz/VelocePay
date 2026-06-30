from pydantic import BaseModel, Field, RedisDsn

class RedisSettings(BaseModel):
    HOST: str = "localhost"
    PORT: int = Field(default=6379, ge=1, le=65535)
    DB: int = Field(default=0, ge=0, le=15)

    @property
    def URL(self) -> str:
        return str(RedisDsn.build(scheme="redis", host=self.HOST, port=self.PORT, path=f"{self.DB}"))

class CelerySettings(BaseModel):
    TASK_ACKS_LATE: bool = True
    WORKER_MAX_TASKS_PER_CHILD: int = Field(default=100, ge=1)
    TASK_TIME_LIMIT: int = Field(default=1800, ge=1)
