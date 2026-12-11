from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class SessionExercises(Base):
    __tablename__ = 'session_exercises'

    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    workout_session_id = Column(ForeignKey("workout_sessions.id"), nullable=False)
    exercise_id = Column(ForeignKey("exercises.id"), nullable=False)
    plan_day_exercise_id = Column(ForeignKey("plan_day_exercises.id"), nullable=True)
    exercise_order = Column(Integer, nullable=False)
    planned_sets = Column(Integer, nullable=True)
    planned_reps_min = Column(Integer, nullable=True)
    planned_reps_max = Column(Integer, nullable=True)
    planned_weight_kg = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
