from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CallerRead(BaseModel):
    id: str
    business_id: str
    name: str | None = None
    phone: str | None = None
    email: str | None = None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)
