from datetime import datetime
from pydantic import BaseModel, ConfigDict


class KnowledgeBaseItemCreate(BaseModel):
    business_id: str
    question: str
    answer: str
    category: str | None = None
    is_active: bool = True


class KnowledgeBaseItemUpdate(BaseModel):
    question: str | None = None
    answer: str | None = None
    category: str | None = None
    is_active: bool | None = None


class KnowledgeBaseItemRead(KnowledgeBaseItemCreate):
    id: str
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
