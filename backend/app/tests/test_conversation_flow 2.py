import json

from app.repositories.conversation_repository import ConversationRepository
from app.services.ai_receptionist import MockAIReceptionistService
from app.services.twilio_stream import TwilioStreamService


def test_summary_generation(db_session):
    service = MockAIReceptionistService(db_session)

    summary = service.create_summary("Caller: My name is Ava. I need an appointment tomorrow.")

    assert "Ava" in summary
    assert "appointment" in summary


def test_twilio_inbound_webhook_returns_connect_stream(client):
    response = client.post("/twilio/inbound-call")

    assert response.status_code == 200
    assert "<Connect>" in response.text
    assert "<Stream url=" in response.text
    assert "/twilio/media-stream" in response.text


def test_twilio_stream_start_and_stop_creates_completed_conversation(db_session):
    service = TwilioStreamService(db_session, default_business_id="test-business")

    start_result = service.handle_message(json.dumps({"event": "start", "start": {"callSid": "CA123"}}))
    service.add_mock_caller_text("My name is Ava Smith and my phone is 416-555-1212. I want a quote.")
    stop_result = service.handle_message(json.dumps({"event": "stop"}))
    conversation = ConversationRepository(db_session).get(start_result["conversation_id"])

    assert start_result["event"] == "start"
    assert stop_result["event"] == "stop"
    assert conversation.twilio_call_sid == "CA123"
    assert conversation.status == "completed"
    assert conversation.detected_intent == "new_lead"
    assert conversation.summary is not None
    assert conversation.caller is not None
    assert conversation.caller.name == "Ava Smith"
