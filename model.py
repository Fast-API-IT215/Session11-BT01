from sqlalchemy import Column, Integer, String, Boolean
from pydantic import BaseModel, Field

from database import Base

# ================= DATABASE =================

class ParkingSlotModel(Base):
    __tablename__ = "parking_slots"

    id = Column(Integer, primary_key=True, autoincrement=True)

    slot_code = Column(String(50), unique=True, nullable=False)

    zone_name = Column(String(255), nullable=False)

    max_weight = Column(Integer, nullable=False)

    is_available = Column(Boolean, default=True)


class ParkingSlotRequestDTO(BaseModel):

    slot_code: str

    zone_name: str = Field(..., min_length=3)

    max_weight: int = Field(..., gt=0)