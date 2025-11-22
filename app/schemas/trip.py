from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.trip import TripStatus


class TripBase(BaseModel):
    source_location: str
    destination_location: str
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    budget_limit: Optional[float] = None


class TripCreate(TripBase):
    source_latitude: Optional[float] = None
    source_longitude: Optional[float] = None
    destination_latitude: Optional[float] = None
    destination_longitude: Optional[float] = None


class TripResponse(TripBase):
    id: int
    user_id: int
    source_latitude: Optional[float]
    source_longitude: Optional[float]
    destination_latitude: Optional[float]
    destination_longitude: Optional[float]
    status: TripStatus
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class Trip(BaseModel):
    pass

