import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_CONNECT: str
    JWT_SECRET: str
    GOOGLE_MAPS_API: str | None = None
    PORT: int = 8000

    class Config:
        env_file = ".env"

settings = Settings()
