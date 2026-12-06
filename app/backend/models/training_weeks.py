from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum



class TrainingWeeks(Base):
    __tablename__ = 'training_weeks'
    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    user_id = Column(ForeignKey('users.id'), nullable = False)
    workout_plan_id = Column(ForeignKey('workout_plans.id'), nullable =False)
    split_type_id = Column(ForeignKey('split_types.id'), nullable = False)
    week_start_date = Column(TIMESTAMP, nullable = False)
    planned_sessions = Column(Integer, nullable = False)
    status = Column(VARCHAR(20), nullable = False)
    created_at = Column(TIMESTAMP, server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now(), nullable=False)
