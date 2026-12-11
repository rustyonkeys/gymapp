from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum


# weekly_schedule_day_id (PK, FK → weekly_schedule_days)
# UUID
# muscle_group_id (PK, FK → muscle_groups)
# UUID

class WeeklyDayMuscles(Base):
    __tablename__ = 'weekly_day_muscles'

    weekly_schedule_day_id = Column(ForeignKey("weekly_schedule_days.id"), primary_key=True, nullable=False)
    muscle_group_id = Column(ForeignKey("muscle_groups.id"), primary_key=True, nullable=False)
    