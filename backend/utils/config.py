from pydantic_settings import BaseSettings, SettingsConfigDict,NoDecode
from pydantic import field_validator
from pathlib import Path
from typing import Annotated

ROOT_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    DATABASE_URL: str

    CLERK_SECRET_KEY: str
    CLERK_JWT_KEY: str | None = None
    CLERK_AUTHORIZED_PARTIES: Annotated[list[str], NoDecode]
    
    @field_validator("CLERK_AUTHORIZED_PARTIES", mode="before")
    @classmethod
    def parse_authorized_parties(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        extra="ignore",
    )


settings = Settings()