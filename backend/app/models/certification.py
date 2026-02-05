from sqlalchemy import Column, Integer, String, Date, Boolean, DECIMAL, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.db.session import Base

class Certification(Base):
    __tablename__ = "certifications"

    id = Column(Integer, primary_key=True, index=True)
    fresher_id = Column(Integer, ForeignKey("freshers.id"), nullable=False)
    certification_name = Column(String, nullable=False)
    provider = Column(String)
    certification_type = Column(String)
    required = Column(Boolean, default=False)
    status = Column(String, default="not_started", index=True)
    completion_date = Column(Date)
    score = Column(DECIMAL(5, 2))
    credential_id = Column(String)
    verification_url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
