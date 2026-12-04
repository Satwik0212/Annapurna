"""Health and readiness endpoints."""

from fastapi import APIRouter
from pydantic import BaseModel

from app.core.config import get_settings
from app.db.session import DatabaseStatus, check_database_readiness

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    """Documented health payload distinguishing process liveness from DB readiness."""

    status: str
    service: str
    environment: str
    database: DatabaseStatus


@router.get("/health", response_model=HealthResponse)
def get_health() -> HealthResponse:
    """Report API process liveness and safe PostgreSQL readiness status."""
    settings = get_settings()
    return HealthResponse(
        status="ok",
        service="annapurna-api",
        environment=settings.app_env,
        database=check_database_readiness(),
    )
