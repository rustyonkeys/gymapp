from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class PlanDayExercise(Base):
    __tablename__ = 'plan_day_exercise'
    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    plan_day_id = Column(ForeignKey('plan_day.id'), nullable = False)
    exercise_id = Column(ForeignKey('exercise.id'), nullable = False)
    exercise_order = Column(Integer, nullable = False)
    target_sets = Column(Integer, nullable = False)
    target_reps_min = Column(Integer, nullable = False)
    target_reps_max = Column(Integer, nullable = False)
    target_weight_kg = Column(Integer, nullable = False)
    target_rest_seconds = Column(Integer, nullable = False)
    notes = Column(Text, nullable = True)