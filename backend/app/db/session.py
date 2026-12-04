"""Lazy SQLAlchemy engine and request-scoped session management."""

from collections.abc import Generator
from typing import Literal

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings

DatabaseStatus = Literal["ready", "unavailable", "not_configured"]

_engine: Engine | None = None
_engine_url: str | None = None
_session_factory: sessionmaker[Session] | None = None


def get_engine() -> Engine:
    """Return a lazily created SQLAlchemy engine for the configured DATABASE_URL."""
    global _engine, _engine_url, _session_factory

    database_url = get_settings().database_url
    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured.")

    if _engine is None or _engine_url != database_url:
        if _engine is not None:
            _engine.dispose()
        _engine = create_engine(
            database_url,
            pool_pre_ping=True,
            connect_args={"connect_timeout": 3},
        )
        _engine_url = database_url
        _session_factory = sessionmaker(
            bind=_engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )

    return _engine


def get_session_factory() -> sessionmaker[Session]:
    """Return the SQLAlchemy session factory, initializing the engine if needed."""
    get_engine()
    assert _session_factory is not None
    return _session_factory


def get_db() -> Generator[Session, None, None]:
    """Yield a request-scoped SQLAlchemy session and close it after the request."""
    session = get_session_factory()()
    try:
        yield session
    finally:
        session.close()


def check_database_readiness() -> DatabaseStatus:
    """Safely check PostgreSQL connectivity without exposing credentials or traces."""
    if not get_settings().database_url:
        return "not_configured"

    try:
        engine = get_engine()
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return "ready"
    except (SQLAlchemyError, OSError):
        return "unavailable"
