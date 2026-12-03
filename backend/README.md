# Project Management and Agenda Arrangement Software

This directory contains the fresh backend foundation. It runs independently of the previous candidate in the repository. The backend assignment shared in the development chat supplies the initial FastAPI, Python, MongoDB and versioned API requirements. Business permissions and workflows still need reconciliation with the project conversations before they are encoded here.

Use Python 3.14. Install the dependencies from this directory into a dedicated virtual environment.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

For local development, start a disposable MongoDB 8 instance on loopback.

```sh
docker run --rm --name agenda-next-mongo -p 127.0.0.1:27019:27017 mongo:8.0
```

In the activated environment, start the HTTP server.

```sh
python -m uvicorn agenda_backend.main:app --host 127.0.0.1 --port 3000
```

- `GET /api/v1/health` checks HTTP liveness.
- `GET /api/v1/ready` checks MongoDB connectivity and returns HTTP 503 when MongoDB is unavailable.
- `GET /docs` opens Swagger UI. `GET /openapi.json` returns the API contract.

The default database is `agenda_next_dev` on port 27019. Override it with `AGENDA_NEXT_MONGODB_URI` and `AGENDA_NEXT_MONGODB_DATABASE`. A single local MongoDB server is enough for these checks. Transactional workflows will require a replica set.
