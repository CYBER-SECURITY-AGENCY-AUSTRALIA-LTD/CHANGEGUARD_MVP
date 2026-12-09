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
python main.py
```

The application reads `APP_NAME` from the environment, defaulting to
`ChangeGuard MVP`, and loads `PAYMENT_CHANGE_API_KEY` from `.env` or the
environment. The example API key is for local development only; set a unique,
strong key when deploying.

Visit `http://127.0.0.1:8000/health` for the health check and
`http://127.0.0.1:8000/docs` for the interactive API documentation.

## Check a payment change

```sh
curl -X POST http://localhost:8000/api/check-payment-change \
  -H "Content-Type: application/json" \
  -H "X-API-KEY: test_key_123" \
  -d '{
    "old_account": "123456789",
    "new_account": "987654321",
    "amount": 10000,
    "change_method": "email"
  }'
```

Different old and new account values return `review_required`; matching
accounts return `no_change`. This starter endpoint does not approve payments
or perform external verification.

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
