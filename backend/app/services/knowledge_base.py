import re
from sqlalchemy.orm import Session
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository


class KnowledgeBaseService:
    def __init__(self, db: Session):
        self.repository = KnowledgeBaseRepository(db)

    def find_answer(self, business_id: str, question: str) -> str | None:
        query_terms = set(re.findall(r"[a-z0-9]+", question.lower()))
        best_score = 0
        best_answer: str | None = None
        for item in self.repository.list(business_id=business_id, active_only=True):
            item_terms = set(re.findall(r"[a-z0-9]+", f"{item.question} {item.category or ''}".lower()))
            score = len(query_terms & item_terms)
            if score > best_score:
                best_score = score
                best_answer = item.answer
        return best_answer
