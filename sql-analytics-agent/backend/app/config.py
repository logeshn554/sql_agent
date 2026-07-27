"""Application configuration using pydantic BaseSettings.

Environment variables (with a .env file) are loaded automatically.
"""

from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    project_name: str = Field(default="SQL Analytics Agent")
    version: str = Field(default="0.1.0")
    jwt_secret_key: str = Field(..., env="JWT_SECRET_KEY")
    database_url: str = Field(..., env="DATABASE_URL")  # e.g. postgresql://user:pw@host/db
    sqlite_url: str = Field(default="sqlite:///./dev.db", env="SQLITE_URL")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
