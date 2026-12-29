from pydantic_settings import BaseSettings, SettingsConfigDict,NoDecode
from pathlib import Path
from typing import Annotated

ROOT_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    DATABASE_URL: str

    CLERK_SECRET_KEY: str
    CLERK_JWT_KEY: str | None = None
    CLERK_AUTHORIZED_PARTIES: Annotated[list[str], NoDecode] = []

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        extra="ignore",
    )


settings = Settings()