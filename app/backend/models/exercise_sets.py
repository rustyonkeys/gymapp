from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class ExerciseSets(Base):
    __tablename__ = 'exercise_sets'

    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    session_exercise_id = Column(ForeignKey("session_exercises.id"), nullable=False)
    set_number = Column(Integer, nullable=False)
    set_type = Column(VARCHAR(20), nullable=False)
    weight_kg = Column(Integer, nullable=True)
    reps = Column(Integer, nullable=True)
    duration_seconds = Column(Integer, nullable=True)
    distance_meters = Column(Integer, nullable=True)
    rpe = Column(Integer, nullable=True) #RPE (Rate of Perceived Exertion) measures how difficult or intense a workout set feels to the individual.
    rir = Column(Integer, nullable=True) #Reps In Reserve.It represents the number of additional repetitions a person could have performed before reaching muscular failure at the end of a set.
    completed_at = Column(TIMESTAMP, nullable=True)
    is_completed = Column(Boolean, nullable=False, default=False)
