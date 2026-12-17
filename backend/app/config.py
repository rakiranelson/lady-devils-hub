from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator, ConfigDict
from pathlib import Path


class Settings(BaseSettings):
    API_PREFIX: str = "/api"
    DEBUG: bool

    DATABASE_URL: str
    TEST_DATABASE_URL: str  # for testing db
    ALLOWED_ORIGINS: str

    DUKE_CLIENT_ID: str = ""
    DUKE_CLIENT_SECRET: str = ""
    DUKE_AUTHORIZATION_URL: str = ""
    DUKE_TOKEN_URL: str = ""
    REDIRECT_URI: str = (
        "http://localhost:3000/auth/callback"  # https://vcm-55838.vm.duke.edu/auth/callback
    )
    SESSION_KEY_SECRET: str = ""

    @field_validator("ALLOWED_ORIGINS")
    @classmethod
    def parse_allowed_origins(cls, v: str) -> List[str]:
        return v.split(",") if v else []

    model_config = ConfigDict(
        env_file=Path(__file__).parent.parent / ".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )


settings = Settings()
