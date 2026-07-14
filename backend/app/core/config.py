from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Database - use SQLite for easier setup
    DATABASE_URL: str = "sqlite:///./quickbite.db"

    # JWT
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]

    class Config:
        env_file = ".env"


settings = Settings()
