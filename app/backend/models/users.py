from sqlalchemy import Boolean, Column, func, Integer, String, Text, ForeignKey, VARCHAR, TIMESTAMP, Enum as SAEnum
# from sqlalchemy.orm import relationship
from app.backend.config.config import Base
import enum

class weights_unit(enum.Enum):
    KG = "kg"
    LBS = "lbs"

class status(enum.Enum):
    INACTIVE = "inactive"
    ACTIVE = 'active'

class User(Base):
    __tablename__ = "users_table"

    id = Column(Integer, unique=True, primary_key=True, index=True, nullable=False)
    email = Column(VARCHAR(255), unique=True, nullable=False)
    password = Column(VARCHAR(255), nullable=False)
    name = Column(VARCHAR(255), nullable=False)
    preferred_weight_unit = Column(SAEnum(weights_unit, name= "user_preferred_weight_unit"), default=weights_unit.KG, nullable=False)
    status = Column(SAEnum(status, name = "user_status"), nullable=False, default=status.ACTIVE)
    created_at = Column(TIMESTAMP, server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now(), nullable=False)