import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from sqlalchemy.orm import Session
from app.models.business import Business
from app.services.knowledge_base import KnowledgeBaseService

ESCALATION_TERMS = {"emergency", "angry", "human", "manager", "refund", "legal", "medical", "complaint"}


@dataclass
class CallerInfo:
    name: str | None = None
    phone: str | None = None
    email: str | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {"name": self.name, "phone": self.phone, "email": self.email}


class AIReceptionistService(ABC):
    @abstractmethod
    def generate_greeting(self, business: Business) -> str: ...
    @abstractmethod
    def classify_intent(self, text: str) -> str: ...
    @abstractmethod
    def answer_question(self, business_id: str, question: str) -> str | None: ...
    @abstractmethod
    def extract_caller_info(self, transcript: str) -> CallerInfo: ...
    @abstractmethod
    def should_escalate(self, text: str, intent: str) -> bool: ...
    @abstractmethod
    def create_summary(self, transcript: str) -> str: ...
    @abstractmethod
    def decide_next_action(self, transcript: str, intent: str) -> str: ...


class MockAIReceptionistService(AIReceptionistService):
    def __init__(self, db: Session):
        self.knowledge_base = KnowledgeBaseService(db)

    def generate_greeting(self, business: Business) -> str:
        return f"Thanks for calling {business.name}. I can help answer questions, take a message, or connect you with a person. May I have your name?"

    def classify_intent(self, text: str) -> str:
        lowered = text.lower()
        if self.should_escalate(lowered, "unknown"):
            return "escalation"
        if any(term in lowered for term in ("appointment", "book", "schedule", "reschedule")):
            return "appointment"
        if any(term in lowered for term in ("price", "cost", "hours", "where")):
            return "faq"
        if any(term in lowered for term in ("lead", "quote", "estimate", "interested")):
            return "new_lead"
        return "general_inquiry"

    def answer_question(self, business_id: str, question: str) -> str | None:
        return self.knowledge_base.find_answer(business_id, question)

    def extract_caller_info(self, transcript: str) -> CallerInfo:
        email = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", transcript)
        phone = re.search(r"(?:\+?1[\s.-]?)?(?:\(?\d{3}\)?[\s.-]?)\d{3}[\s.-]?\d{4}", transcript)
        name = re.search(r"(?:my name is|this is|i am|i'm)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)", transcript, re.IGNORECASE)
        return CallerInfo(name=name.group(1).strip() if name else None, phone=phone.group(0).strip() if phone else None, email=email.group(0).strip() if email else None)

    def should_escalate(self, text: str, intent: str) -> bool:
        return intent == "escalation" or bool(set(re.findall(r"[a-z]+", text.lower())) & ESCALATION_TERMS)

    def create_summary(self, transcript: str) -> str:
        compact = " ".join(transcript.split())
        return "Call ended before a transcript was captured." if not compact else compact[:240] + ("..." if len(compact) > 240 else "")

    def decide_next_action(self, transcript: str, intent: str) -> str:
        if self.should_escalate(transcript, intent):
            return "Escalate to the business owner for human follow-up."
        if intent == "appointment":
            return "Review requested appointment details and confirm availability."
        if intent == "new_lead":
            return "Follow up with the caller as a new lead."
        return "No immediate action required."
