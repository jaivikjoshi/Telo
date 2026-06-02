from datetime import datetime
from pydantic import BaseModel, ConfigDict


class EscalationRead(BaseModel):
    id: str
    business_id: str
    conversation_id: str
    reason: str
    urgency: str
    status: str
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
