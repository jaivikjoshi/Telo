# AI Receptionist Backend

FastAPI backend for the AI Phone Receptionist MVP.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `DATABASE_URL` to Postgres for production-like use. The app defaults to SQLite if no `.env` is present.

## Run

```bash
uvicorn app.main:app --reload
```

## Migrations

```bash
alembic upgrade head
```

## Tests

```bash
pytest
```

Configure Twilio Voice webhooks to `POST /twilio/inbound-call`.
