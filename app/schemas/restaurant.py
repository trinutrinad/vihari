from pydantic import BaseModel
from typing import Optional, List, Dict


class RestaurantBase(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    cuisine_type: Optional[str] = None
    price_range_min: Optional[float] = None
    price_range_max: Optional[float] = None
    rating: Optional[float] = None
    operating_hours: Optional[Dict[str, str]] = None
    menu_url: Optional[str] = None
    images: Optional[List[str]] = None
    phone_number: Optional[str] = None
    website: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class RestaurantResponse(RestaurantBase):
    id: int

    class Config:
        from_attributes = True


class RestaurantSearch(BaseModel):
    latitude: float
    longitude: float
    radius: Optional[int] = 5000  # meters
    cuisine_type: Optional[str] = None
    min_rating: Optional[float] = None
    max_price: Optional[float] = None
    city: Optional[str] = None
    country: Optional[str] = None


class Restaurant(BaseModel):
    pass

