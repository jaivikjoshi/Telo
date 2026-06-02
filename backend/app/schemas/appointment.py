from datetime import datetime
from pydantic import BaseModel, ConfigDict


class AppointmentRead(BaseModel):
    id: str
    business_id: str
    caller_id: str
    conversation_id: str
    start_time: datetime | None = None
    end_time: datetime | None = None
    reason: str | None = None
    status: str
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
