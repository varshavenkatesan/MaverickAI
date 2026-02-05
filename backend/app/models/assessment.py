from sqlalchemy import Column, Integer, String, Text, DECIMAL, ForeignKey, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from app.db.session import Base

class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True, index=True)
    fresher_id = Column(Integer, ForeignKey("freshers.id"), nullable=False)
    # schedule_id = Column(Integer, ForeignKey("training_schedules.id")) # TODO
    assessment_type = Column(String, nullable=False, index=True) # quiz, coding, assignment
    title = Column(String, nullable=False)
    description = Column(Text)
    submission_date = Column(DateTime(timezone=True))
    evaluation_date = Column(DateTime(timezone=True))
    score = Column(DECIMAL(5, 2))
    max_score = Column(DECIMAL(5, 2))
    normalized_score = Column(DECIMAL(5, 2))
    feedback = Column(Text)
    ai_analysis = Column(JSON)
    status = Column(String, default="pending", index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey("assessments.id"))
    questions = Column(JSON, nullable=False)
    answers = Column(JSON, nullable=False)
    topic_breakdown = Column(JSON)
