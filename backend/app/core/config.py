"""Typed environment-based application settings."""

from functools import lru_cache
from typing import Annotated, Literal

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and optional .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_env: Literal["development", "test", "staging", "production"] = "development"
    app_debug: bool = False
    app_name: str = "Annapurna API"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    database_url: str | None = Field(default=None)
    cors_allowed_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["http://localhost:5173"]
    )

    @field_validator("database_url", mode="before")
    @classmethod
    def _normalize_database_url(cls, value: object) -> str | None:
        if value is None:
            return None
        if isinstance(value, str):
            stripped = value.strip()
            return stripped or None
        raise ValueError("DATABASE_URL must be a string")

    @field_validator("cors_allowed_origins", mode="before")
    @classmethod
    def _parse_cors_origins(cls, value: object) -> list[str]:
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        if isinstance(value, list):
            return [str(origin).strip() for origin in value if str(origin).strip()]
        raise ValueError("CORS_ALLOWED_ORIGINS must be a comma-separated string or list")

    @model_validator(mode="after")
    def _validate_environment_requirements(self) -> "Settings":
        if self.database_url is not None and not self.database_url.startswith("postgresql"):
            raise ValueError("DATABASE_URL must use a postgresql scheme (e.g. postgresql+psycopg://...)")

        if self.app_env in {"staging", "production"}:
            if not self.database_url:
                raise ValueError(
                    f"DATABASE_URL is required when APP_ENV={self.app_env}"
                )
            if self.app_debug:
                raise ValueError(
                    f"APP_DEBUG must be false when APP_ENV={self.app_env}"
                )
            if "change_me" in self.database_url:
                raise ValueError(
                    f"DATABASE_URL must not use placeholder credentials when APP_ENV={self.app_env}"
                )

        return self


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
