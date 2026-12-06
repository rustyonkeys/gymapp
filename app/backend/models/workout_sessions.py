from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class WorkoutSessions(Base):
    __tablename__ = 'workout_sessions'

    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    user_id = Column(ForeignKey("users.id"), nullable=False)
    workout_plan_id = Column(ForeignKey("workout_plans.id"), nullable=True)
    plan_day_id = Column(ForeignKey("plan_days.id"), nullable=True)
    weekly_schedule_day_id = Column(ForeignKey("weekly_schedule_days.id"), nullable=True)
    name = Column(VARCHAR(150), nullable=False)
    started_at = Column(TIMESTAMP, nullable=False)
    ended_at = Column(TIMESTAMP, nullable=True)
    status = Column(VARCHAR(20), nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now(), nullable=False)
