from sqlalchemy.orm import Session
from app.models.knowledge_base import KnowledgeBaseItem
from app.schemas.knowledge_base import KnowledgeBaseItemCreate, KnowledgeBaseItemUpdate


class KnowledgeBaseRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, payload: KnowledgeBaseItemCreate) -> KnowledgeBaseItem:
        item = KnowledgeBaseItem(**payload.model_dump())
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def list(self, business_id: str | None = None, active_only: bool = False) -> list[KnowledgeBaseItem]:
        query = self.db.query(KnowledgeBaseItem).order_by(KnowledgeBaseItem.created_at.desc())
        if business_id:
            query = query.filter_by(business_id=business_id)
        if active_only:
            query = query.filter_by(is_active=True)
        return query.all()

    def get(self, item_id: str) -> KnowledgeBaseItem | None:
        return self.db.get(KnowledgeBaseItem, item_id)

    def update(self, item_id: str, payload: KnowledgeBaseItemUpdate) -> KnowledgeBaseItem | None:
        item = self.get(item_id)
        if item is None:
            return None
        for key, value in payload.model_dump(exclude_unset=True).items():
            setattr(item, key, value)
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item_id: str) -> bool:
        item = self.get(item_id)
        if item is None:
            return False
        self.db.delete(item)
        self.db.commit()
        return True
