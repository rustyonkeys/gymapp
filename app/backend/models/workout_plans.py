from sqlalchemy import Boolean, Column, func, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class WorkoutPlan(Base):
    __tablename__ = 'workout_plans'

    id = Column(Integer, unique=True, primary_key=True, index=True, nullable=False)
    user_id = Column(ForeignKey('users_table.id'), nullable = False)
    split_type_id = Column(ForeignKey('split_types.id'), nullable = False)
    name = Column(VARCHAR(150), nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now(), nullable=False)