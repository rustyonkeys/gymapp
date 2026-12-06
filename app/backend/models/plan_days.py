from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class PlanDay(Base):
    __tablename__ = 'plan_days'
    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    workout_plan_id = Column(ForeignKey("workout_plans.id"), nullable= False)
    name = Column(VARCHAR(100), nullable=False)
    day_order = Column(Integer, nullable=False)
    notes = Column(Text, nullable=True)