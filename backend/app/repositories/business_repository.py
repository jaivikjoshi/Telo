from sqlalchemy.orm import Session
from app.models.business import Business
from app.schemas.business import BusinessCreate


class BusinessRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, business_id: str) -> Business | None:
        return self.db.get(Business, business_id)

    def upsert(self, payload: BusinessCreate) -> Business:
        business = self.get(payload.id) if payload.id else None
        if business is None:
            business = Business(**payload.model_dump(exclude_none=True))
            self.db.add(business)
        else:
            for key, value in payload.model_dump(exclude={"id"}).items():
                setattr(business, key, value)
        self.db.commit()
        self.db.refresh(business)
        return business

    def first_or_create_default(self, business_id: str | None = None) -> Business:
        if business_id and (existing := self.get(business_id)):
            return existing
        if existing := self.db.query(Business).first():
            return existing
        business = Business(id=business_id, name="Demo Business", timezone="America/Toronto")
        self.db.add(business)
        self.db.commit()
        self.db.refresh(business)
        return business
