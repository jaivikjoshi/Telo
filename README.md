# AI Receptionist

[![Tests](https://github.com/jaivikjoshi/Telo/actions/workflows/tests.yml/badge.svg)](https://github.com/jaivikjoshi/Telo/actions/workflows/tests.yml)

AI Receptionist is a production-style MVP for receiving Twilio phone calls, connecting live call events to an AI receptionist pipeline, collecting caller details, answering approved FAQs, escalating sensitive calls, and saving transcripts and summaries for a business dashboard.

## Architecture

- `backend/`: FastAPI, WebSockets, SQLAlchemy, Alembic, Pydantic, pytest.
- `frontend/`: Next.js, TypeScript, Tailwind CSS dashboard.
- Database schema is PostgreSQL-compatible and uses SQLAlchemy models plus Alembic migrations.
- AI logic is behind `AIReceptionistService`; the current implementation is deterministic and mocked for local development.
- Twilio logic is isolated in the Twilio router and `TwilioStreamService`.

## Local Setup

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Open http://localhost:3000.

## Environment Variables

Backend:

```text
BACKEND_PUBLIC_URL=
DATABASE_URL=
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=
OPENAI_API_KEY=
DEFAULT_BUSINESS_ID=
```

Frontend:

```text
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_DEFAULT_BUSINESS_ID=
```

## Migrations

```bash
cd backend
alembic upgrade head
```

The default `.env.example` uses a Postgres URL. For Supabase, use the Supabase Postgres connection string as `DATABASE_URL`.

## Tests

```bash
cd backend
pytest
```

Tests cover health, knowledge base CRUD basics, escalation detection, summary generation, and Twilio TwiML generation.

## Twilio Webhook

Set your Twilio Voice webhook to:

```text
POST https://your-public-backend.example.com/twilio/inbound-call
```

Set `BACKEND_PUBLIC_URL` to that same public backend origin. The inbound webhook returns TwiML:

```xml
<Connect>
  <Stream url="wss://your-public-backend.example.com/twilio/media-stream" />
</Connect>
```

For local tunneling, point `BACKEND_PUBLIC_URL` at your ngrok or Cloudflare Tunnel URL.

## Current MVP Limitations

- Media stream audio is parsed and logged structurally, but not transcribed from real audio yet.
- The receptionist uses deterministic mocked AI behavior.
- FAQ search is simple keyword matching.
- Appointment booking is a placeholder service.
- Escalation records are created, but outbound human transfer is not implemented.

## Next Steps For Real Voice AI

1. Replace `MockAIReceptionistService` with an OpenAI-compatible implementation.
2. Stream decoded Twilio mu-law audio from `TwilioStreamService._handle_media` into a realtime speech model.
3. Convert AI audio responses back to Twilio-compatible media stream messages.
4. Add webhook signature validation for Twilio requests.
5. Add authentication to the dashboard.
6. Connect appointment booking to a real calendar provider.
