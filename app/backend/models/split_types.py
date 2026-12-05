from sqlalchemy import Boolean, func, Column, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class Split(Base):
    __tablename__ = 'split_types'
    id = Column(Integer, unique = True, primary_key = True, nullable = False, index = True)
    name = Column(VARCHAR(100), nullable = False)
    description = Column(Text, nullable = True)