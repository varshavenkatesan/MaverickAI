from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.session import get_db
from app.models.fresher import Fresher
from pydantic import BaseModel, EmailStr
from datetime import date

router = APIRouter()

class FresherCreate(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    department: str
    role: str
    joining_date: date
    education: dict
    skills: dict

class FresherOut(FresherCreate):
    id: int
    onboarding_status: str
    overall_progress: float

    class Config:
        orm_mode = True

@router.post("/", response_model=FresherOut)
def create_fresher(fresher: FresherCreate, db: Session = Depends(get_db)):
    db_fresher = Fresher(**fresher.dict())
    db.add(db_fresher)
    db.commit()
    db.refresh(db_fresher)
    # TODO: Trigger Onboarding Agent
    return db_fresher

@router.get("/", response_model=List[FresherOut])
def list_freshers(department: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Fresher)
    if department:
        query = query.filter(Fresher.department == department)
    return query.all()

@router.get("/{fresher_id}", response_model=FresherOut)
def get_fresher(fresher_id: int, db: Session = Depends(get_db)):
    fresher = db.query(Fresher).filter(Fresher.id == fresher_id).first()
    if not fresher:
        raise HTTPException(status_code=404, detail="Fresher not found")
    return fresher
