from sqlalchemy.orm import Session
from app.models.caller import Caller


class CallerRepository:
    def __init__(self, db: Session):
        self.db = db

    def upsert_from_info(self, business_id: str, info: dict[str, str | None]) -> Caller | None:
        if not any(info.get(key) for key in ("name", "phone", "email")):
            return None
        caller = self.db.query(Caller).filter_by(business_id=business_id, phone=info.get("phone")).first() if info.get("phone") else None
        if caller is None:
            caller = Caller(business_id=business_id)
            self.db.add(caller)
        for key in ("name", "phone", "email"):
            if info.get(key):
                setattr(caller, key, info[key])
        self.db.commit()
        self.db.refresh(caller)
        return caller
