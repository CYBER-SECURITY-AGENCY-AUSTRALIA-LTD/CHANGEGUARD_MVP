# ChangeGuard MVP

Payment Change Control API — CSA PayTrust Module M2.

## Quick Start

Clone the repository:

```sh
git clone https://github.com/Griffindor888/CHANGEGUARD_MVP.git
cd CHANGEGUARD_MVP
```

Set up and run the application (requires Python 3.12 or later):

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
