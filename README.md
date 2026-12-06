# ChangeGuard MVP

Starter FastAPI application for the CSA PayTrust M2 payment change verification API.
Payment verification functionality has not yet been implemented.

## Local setup

Requires Python 3.12 or later.

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
set -a
. ./.env
set +a
uvicorn main:app --reload
```

The application reads `APP_NAME` from the environment, defaulting to
`ChangeGuard MVP`. The `.env` file is not loaded automatically for local
Python execution; export it as shown above.

Visit `http://127.0.0.1:8000/health` for the health check and
`http://127.0.0.1:8000/docs` for the interactive API documentation.

## Docker Compose

With Docker and Docker Compose installed:

```sh
cp .env.example .env
docker compose up --build
```

Compose reads `APP_NAME` from `.env` and exposes the application on port 8000.
The `.env` file is optional; the default name is used if it is absent.

## Tests

```sh
python -m unittest discover -s tests
```
