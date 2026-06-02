import base64
import json
from sqlalchemy.orm import Session
from app.models.conversation import Conversation
from app.repositories.business_repository import BusinessRepository
from app.repositories.caller_repository import CallerRepository
from app.repositories.conversation_repository import ConversationRepository
from app.services.ai_receptionist import MockAIReceptionistService
from app.services.escalation import EscalationService
from app.services.summarizer import SummarizerService


class TwilioStreamService:
    def __init__(self, db: Session, default_business_id: str | None = None):
        self.business_repository = BusinessRepository(db)
        self.conversation_repository = ConversationRepository(db)
        self.caller_repository = CallerRepository(db)
        self.ai = MockAIReceptionistService(db)
        self.summarizer = SummarizerService(self.ai)
        self.escalation_service = EscalationService(db)
        self.default_business_id = default_business_id
        self.conversation: Conversation | None = None

    def handle_message(self, raw_message: str) -> dict[str, str | None]:
        message = json.loads(raw_message)
        event = message.get("event")
        if event == "connected":
            return {"event": "connected", "conversation_id": None}
        if event == "start":
            return self._handle_start(message)
        if event == "media":
            return self._handle_media(message)
        if event == "stop":
            return self._handle_stop()
        return {"event": event or "ignored", "conversation_id": self.conversation.id if self.conversation else None}

    def _handle_start(self, message: dict) -> dict[str, str | None]:
        business = self.business_repository.first_or_create_default(self.default_business_id)
        self.conversation = self.conversation_repository.create(business.id, message.get("start", {}).get("callSid"))
        greeting = self.ai.generate_greeting(business)
        self.conversation_repository.update_transcript(self.conversation, f"Receptionist: {greeting}")
        # Real implementation: stream this generated greeting back to Twilio as audio.
        return {"event": "start", "conversation_id": self.conversation.id}

    def _handle_media(self, message: dict) -> dict[str, str | None]:
        if not self.conversation:
            return {"event": "media_without_conversation", "conversation_id": None}
        payload = message.get("media", {}).get("payload", "")
        if payload:
            base64.b64decode(payload + "=" * (-len(payload) % 4))
        # Real implementation: send decoded mu-law audio to a realtime AI model and stream audio responses back to Twilio.
        return {"event": "media", "conversation_id": self.conversation.id}

    def add_mock_caller_text(self, text: str) -> None:
        if not self.conversation:
            return
        self.conversation_repository.update_transcript(self.conversation, f"Caller: {text}")
        intent = self.ai.classify_intent(text)
        if answer := self.ai.answer_question(self.conversation.business_id, text):
            self.conversation_repository.update_transcript(self.conversation, f"Receptionist: {answer}")
        if self.ai.should_escalate(text, intent):
            self.escalation_service.create(self.conversation.business_id, self.conversation.id, text, urgency="high")

    def _handle_stop(self) -> dict[str, str | None]:
        if not self.conversation:
            return {"event": "stop_without_conversation", "conversation_id": None}
        transcript = self.conversation.transcript_text or ""
        caller = self.caller_repository.upsert_from_info(self.conversation.business_id, self.ai.extract_caller_info(transcript).as_dict())
        summary, intent, next_action = self.summarizer.summarize(transcript)
        status = "escalated" if self.ai.should_escalate(transcript, intent) else "completed"
        if status == "escalated":
            self.escalation_service.create(self.conversation.business_id, self.conversation.id, transcript, urgency="high")
        self.conversation_repository.complete(self.conversation, summary=summary, detected_intent=intent, next_action=next_action, caller_id=caller.id if caller else None, status=status)
        return {"event": "stop", "conversation_id": self.conversation.id}
