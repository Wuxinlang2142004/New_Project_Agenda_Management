from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, Request, Response, status
from pydantic import BaseModel
from pymongo import AsyncMongoClient
from pymongo.errors import PyMongoError

from .config import Settings


class Health(BaseModel):
    status: Literal["healthy"] = "healthy"


class Readiness(BaseModel):
    status: Literal["ready", "unavailable"]


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings if settings is not None else Settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        async with AsyncMongoClient(
            config.mongodb_uri.get_secret_value(),
            timeoutMS=config.mongodb_timeout_ms,
            tz_aware=True,
        ) as client:
            app.state.database = client[config.mongodb_database]
            yield

    app = FastAPI(
        title="Project Management and Agenda Arrangement Software",
        version="0.1.0",
        lifespan=lifespan,
    )

    @app.get("/api/v1/health", tags=["System"])
    async def health() -> Health:
        """Report whether the HTTP server is responding."""
        return Health()

    @app.get(
        "/api/v1/ready",
        tags=["System"],
        responses={503: {"model": Readiness, "description": "MongoDB unavailable"}},
    )
    async def readiness(request: Request, response: Response) -> Readiness:
        """Check connectivity with the configured MongoDB instance."""
        try:
            await request.app.state.database.command("ping")
        except PyMongoError:
            response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
            return Readiness(status="unavailable")
        return Readiness(status="ready")

    return app


app = create_app()
