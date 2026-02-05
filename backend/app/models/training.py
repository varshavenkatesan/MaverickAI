from sqlalchemy import Column, Integer, String, Date, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.db.session import Base

class TrainingSchedule(Base):
    __tablename__ = "training_schedules"

    id = Column(Integer, primary_key=True, index=True)
    fresher_id = Column(Integer, ForeignKey("freshers.id"), nullable=False)
    training_date = Column(Date, nullable=False, index=True)
    topic = Column(String, nullable=False)
    description = Column(Text)
    type = Column(String, nullable=False) # daily_quiz, coding_challenge, etc.
    status = Column(String, default="scheduled", index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
