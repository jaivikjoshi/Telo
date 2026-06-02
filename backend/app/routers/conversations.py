from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.conversation_repository import ConversationRepository
from app.schemas.conversation import ConversationListItem, ConversationRead

router = APIRouter(prefix="/conversations", tags=["conversations"])


@router.get("", response_model=list[ConversationListItem])
def list_conversations(business_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    rows = ConversationRepository(db).list(business_id)
    return [
        ConversationListItem(
            id=c.id, business_id=c.business_id, caller_id=c.caller_id,
            caller_name=c.caller.name if c.caller else None, caller_phone=c.caller.phone if c.caller else None,
            twilio_call_sid=c.twilio_call_sid, status=c.status, detected_intent=c.detected_intent,
            summary=c.summary, next_action=c.next_action, started_at=c.started_at, ended_at=c.ended_at,
        )
        for c in rows
    ]


@router.get("/{conversation_id}", response_model=ConversationRead)
def get_conversation(conversation_id: str, db: Session = Depends(get_db)):
    conversation = ConversationRepository(db).get(conversation_id)
    if conversation is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation
