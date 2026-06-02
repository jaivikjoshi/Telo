# AI Receptionist Backend

FastAPI backend for the AI Phone Receptionist MVP.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `DATABASE_URL` to Postgres for production-like use. The app defaults to SQLite if no `.env` is present, which is useful for a quick local demo.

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

## Twilio

Configure the voice webhook for your Twilio phone number:

```text
POST https://your-public-backend.example.com/twilio/inbound-call
```

The webhook returns TwiML with `<Connect><Stream>` pointing to `/twilio/media-stream`.
