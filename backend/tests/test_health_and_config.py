"""Tests for backend foundation: app startup, /health, settings, and Alembic wiring."""

from pathlib import Path

import pytest
from alembic.config import Config
from alembic.script import ScriptDirectory
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.core.config import Settings, get_settings
from app.db.base import Base
from app.main import create_app


@pytest.fixture(autouse=True)
def _clear_settings_cache() -> None:
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_health_without_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.delenv("DATABASE_URL", raising=False)

    app = create_app()
    client = TestClient(app)

    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "annapurna-api",
        "environment": "test",
        "database": "not_configured",
    }


def test_health_with_unreachable_database_does_not_leak_secrets(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    secret_url = "postgresql+psycopg://secret_user:super_secret_pw@127.0.0.1:59999/annapurna_test"
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("DATABASE_URL", secret_url)

    app = create_app()
    client = TestClient(app)

    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload == {
        "status": "ok",
        "service": "annapurna-api",
        "environment": "test",
        "database": "unavailable",
    }
    assert "super_secret_pw" not in response.text
    assert "secret_user" not in response.text
    assert "59999" not in response.text


def test_settings_load_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("APP_DEBUG", "true")
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173")

    settings = Settings(_env_file=None)
    assert settings.app_env == "development"
    assert settings.app_debug is True
    assert settings.cors_allowed_origins == [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]


def test_settings_fail_on_missing_production_database_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError, match="DATABASE_URL is required"):
        Settings(_env_file=None)


def test_settings_fail_on_placeholder_production_database_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql+psycopg://annapurna_user:change_me@localhost:5432/annapurna_prod",
    )

    with pytest.raises(ValidationError, match="placeholder credentials"):
        Settings(_env_file=None)


def test_alembic_config_and_metadata_load_without_credentials() -> None:
    backend_dir = Path(__file__).resolve().parents[1]
    alembic_cfg = Config(str(backend_dir / "alembic.ini"))
    alembic_cfg.set_main_option("script_location", str(backend_dir / "migrations"))

    script = ScriptDirectory.from_config(alembic_cfg)
    revisions = list(script.walk_revisions())

    assert len(revisions) == 1
    assert revisions[0].revision == "20261204_0001"
    assert Base.metadata is not None
