from datetime import datetime
from sqlalchemy.orm import Session, joinedload
from app.models.conversation import Conversation


class ConversationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, business_id: str, twilio_call_sid: str | None = None) -> Conversation:
        conversation = Conversation(business_id=business_id, twilio_call_sid=twilio_call_sid, status="active")
        self.db.add(conversation)
        self.db.commit()
        self.db.refresh(conversation)
        return conversation

    def get(self, conversation_id: str) -> Conversation | None:
        return self.db.query(Conversation).options(joinedload(Conversation.caller)).filter_by(id=conversation_id).first()

    def list(self, business_id: str | None = None) -> list[Conversation]:
        query = self.db.query(Conversation).options(joinedload(Conversation.caller)).order_by(Conversation.started_at.desc())
        return query.filter_by(business_id=business_id).all() if business_id else query.all()

    def update_transcript(self, conversation: Conversation, line: str) -> Conversation:
        conversation.transcript_text = ((conversation.transcript_text or "") + "\n" + line).strip()
        self.db.commit()
        self.db.refresh(conversation)
        return conversation

    def complete(self, conversation: Conversation, *, summary: str, detected_intent: str, next_action: str, caller_id: str | None = None, status: str = "completed") -> Conversation:
        conversation.summary = summary
        conversation.detected_intent = detected_intent
        conversation.next_action = next_action
        conversation.status = status
        conversation.caller_id = caller_id
        conversation.ended_at = datetime.utcnow()
        self.db.commit()
        self.db.refresh(conversation)
        return conversation
