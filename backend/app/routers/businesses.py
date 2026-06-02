from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.business_repository import BusinessRepository
from app.schemas.business import BusinessCreate, BusinessRead

router = APIRouter(prefix="/businesses", tags=["businesses"])


@router.post("", response_model=BusinessRead)
def upsert_business(payload: BusinessCreate, db: Session = Depends(get_db)):
    return BusinessRepository(db).upsert(payload)


@router.get("/{business_id}", response_model=BusinessRead)
def get_business(business_id: str, db: Session = Depends(get_db)):
    business = BusinessRepository(db).get(business_id)
    if business is None:
        raise HTTPException(status_code=404, detail="Business not found")
    return business
