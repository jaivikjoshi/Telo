from datetime import datetime
from pydantic import BaseModel, ConfigDict


class BusinessCreate(BaseModel):
    id: str | None = None
    name: str
    phone_number: str | None = None
    address: str | None = None
    timezone: str = "America/Toronto"
    escalation_phone: str | None = None


class BusinessRead(BusinessCreate):
    id: str
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
