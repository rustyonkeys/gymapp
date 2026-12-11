from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

# id (PK)
# UUID
# training_week_id (FK → training_weeks)
# UUID
# plan_day_id (FK → plan_days)
# UUID, nullable
# scheduled_date
# DATE
# name
# VARCHAR(100)
# day_type
# VARCHAR(20)
# status
# VARCHAR(20)
# notes
# TEXT
# updated_at
# TIMESTAMP

class WeeklyScheduleDays(Base):
    __tablename__ = 'weekly_schedule_days'

    id = Column(Integer, unique=True, primary_key=True, nullable=False, index=True)
    training_week_id = Column(ForeignKey('training_weeks.id'), nullable=False)
    plan_day_id = Column(ForeignKey('plan_days.id'), nullable=True)
    scheduled_date = Column(TIMESTAMP, nullable=False)
    name = Column(VARCHAR(100), nullable=False)
    day_type = Column(VARCHAR(20), nullable=False)
    status = Column(VARCHAR(20), nullable=False)
    notes = Column(Text, nullable=True)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now(), nullable=False)
