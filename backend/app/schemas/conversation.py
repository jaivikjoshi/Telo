from datetime import datetime
from pydantic import BaseModel, ConfigDict

from app.schemas.caller import CallerRead


class ConversationRead(BaseModel):
    id: str
    business_id: str
    caller_id: str | None = None
    twilio_call_sid: str | None = None
    channel: str
    status: str
    detected_intent: str | None = None
    transcript_text: str | None = None
    summary: str | None = None
    next_action: str | None = None
    started_at: datetime
    ended_at: datetime | None = None
    created_at: datetime
    updated_at: datetime
    caller: CallerRead | None = None
    model_config = ConfigDict(from_attributes=True)


class ConversationListItem(BaseModel):
    id: str
    business_id: str
    caller_id: str | None = None
    caller_name: str | None = None
    caller_phone: str | None = None
    twilio_call_sid: str | None = None
    status: str
    detected_intent: str | None = None
    summary: str | None = None
    next_action: str | None = None
    started_at: datetime
    ended_at: datetime | None = None
