from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.conversation import Conversation

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/stats")
def stats(business_id: str | None = Query(default=None), db: Session = Depends(get_db)) -> dict[str, int]:
    query = db.query(Conversation)
    if business_id:
        query = query.filter_by(business_id=business_id)
    conversations = query.all()
    return {
        "total_calls": len(conversations),
        "completed_calls": len([c for c in conversations if c.status == "completed"]),
        "escalated_calls": len([c for c in conversations if c.status == "escalated"]),
        "new_leads": len([c for c in conversations if c.detected_intent == "new_lead"]),
    }
