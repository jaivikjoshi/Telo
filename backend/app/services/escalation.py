from sqlalchemy.orm import Session
from app.models.escalation import Escalation


class EscalationService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, business_id: str, conversation_id: str, reason: str, urgency: str = "medium") -> Escalation:
        escalation = Escalation(business_id=business_id, conversation_id=conversation_id, reason=reason, urgency=urgency, status="pending")
        self.db.add(escalation)
        self.db.commit()
        self.db.refresh(escalation)
        return escalation
