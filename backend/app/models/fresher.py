from sqlalchemy import Column, Integer, String, Date, JSON, ForeignKey, DateTime, DECIMAL
from sqlalchemy.sql import func
from app.db.session import Base

class Fresher(Base):
    __tablename__ = "freshers"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String)
    department = Column(String, nullable=False, index=True)
    role = Column(String, nullable=False)
    joining_date = Column(Date, nullable=False)
    # batch_id = Column(Integer, ForeignKey("batches.id")) # TODO: Implement Batch model
    education = Column(JSON)
    skills = Column(JSON)
    onboarding_status = Column(String, default="active", index=True)
    risk_score = Column(DECIMAL(3, 2))
    overall_progress = Column(DECIMAL(5, 2), default=0.0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
