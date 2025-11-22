from pydantic import BaseModel
from typing import Optional, List


class HotelBase(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    rating: Optional[float] = None
    price_range_min: Optional[float] = None
    price_range_max: Optional[float] = None
    amenities: Optional[List[str]] = None
    description: Optional[str] = None
    images: Optional[List[str]] = None
    external_booking_url: Optional[str] = None
    phone_number: Optional[str] = None
    website: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class HotelResponse(HotelBase):
    id: int

    class Config:
        from_attributes = True


class HotelSearch(BaseModel):
    latitude: float
    longitude: float
    radius: Optional[int] = 5000  # meters
    min_rating: Optional[float] = None
    max_price: Optional[float] = None
    amenities: Optional[List[str]] = None
    city: Optional[str] = None
    country: Optional[str] = None


class Hotel(BaseModel):
    pass

