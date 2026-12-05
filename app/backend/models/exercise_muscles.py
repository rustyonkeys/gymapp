from sqlalchemy import Boolean, Column, func, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

# exercise_id (PK, FK → exercises)
# UUID
# muscle_group_id (PK, FK → muscle_groups)
# UUID
# role
# VARCHAR(20)



class ExerciseMuscle(Base):
    __tablename__ = "exercise_muscles"

    exercise_id = Column(ForeignKey("exercise.id"), primary_key = True, nullable =False)
    muscle_grp_id = Column(ForeignKey("muscle_groups.id"), primary_key = True, nullable= False)
    role = Column(VARCHAR(20), nullable = False)