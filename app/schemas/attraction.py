from pydantic import BaseModel
from typing import Optional, List, Dict


class AttractionBase(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    category: Optional[str] = None
    entry_fee: Optional[float] = None
    operating_hours: Optional[Dict[str, str]] = None
    description: Optional[str] = None
    images: Optional[List[str]] = None
    rating: Optional[float] = None
    phone_number: Optional[str] = None
    website: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class AttractionResponse(AttractionBase):
    id: int

    class Config:
        from_attributes = True


class AttractionSearch(BaseModel):
    latitude: float
    longitude: float
    radius: Optional[int] = 10000  # meters
    category: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class Attraction(BaseModel):
    pass

