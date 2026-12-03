from unittest.mock import AsyncMock

from fastapi.testclient import TestClient
from pymongo.errors import ConnectionFailure

from agenda_backend.main import create_app


def test_health_is_independent_of_mongodb():
    app = create_app()
    with TestClient(app) as client:
        database = AsyncMock()
        app.state.database = database

        response = client.get("/api/v1/health")

        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
        database.command.assert_not_awaited()


def test_readiness_pings_mongodb():
    app = create_app()
    with TestClient(app) as client:
        database = AsyncMock()
        app.state.database = database

        response = client.get("/api/v1/ready")

        assert response.status_code == 200
        assert response.json() == {"status": "ready"}
        database.command.assert_awaited_once_with("ping")


def test_readiness_returns_generic_error_when_mongodb_is_down():
    app = create_app()
    with TestClient(app) as client:
        database = AsyncMock()
        database.command.side_effect = ConnectionFailure("internal connection details")
        app.state.database = database

        response = client.get("/api/v1/ready")

        assert response.status_code == 503
        assert response.json() == {"status": "unavailable"}
        assert client.get("/api/v1/health").status_code == 200
