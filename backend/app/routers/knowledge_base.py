from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
from app.schemas.knowledge_base import KnowledgeBaseItemCreate, KnowledgeBaseItemRead, KnowledgeBaseItemUpdate

router = APIRouter(prefix="/knowledge-base", tags=["knowledge-base"])


@router.post("", response_model=KnowledgeBaseItemRead, status_code=status.HTTP_201_CREATED)
def create_item(payload: KnowledgeBaseItemCreate, db: Session = Depends(get_db)):
    return KnowledgeBaseRepository(db).create(payload)


@router.get("", response_model=list[KnowledgeBaseItemRead])
def list_items(business_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    return KnowledgeBaseRepository(db).list(business_id=business_id)


@router.put("/{item_id}", response_model=KnowledgeBaseItemRead)
def update_item(item_id: str, payload: KnowledgeBaseItemUpdate, db: Session = Depends(get_db)):
    item = KnowledgeBaseRepository(db).update(item_id, payload)
    if item is None:
        raise HTTPException(status_code=404, detail="Knowledge base item not found")
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: str, db: Session = Depends(get_db)):
    if not KnowledgeBaseRepository(db).delete(item_id):
        raise HTTPException(status_code=404, detail="Knowledge base item not found")
    return None
