from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.hotel import Hotel
from app.schemas.hotel import HotelResponse, HotelSearch
from app.utils.dependencies import get_current_active_user
from app.utils.distance import calculate_distance_meters
from app.models.user import User

router = APIRouter(prefix="/api/hotels", tags=["Hotels"])


@router.get("/search", response_model=List[HotelResponse])
async def search_hotels(
    latitude: float = Query(..., description="Latitude of search location"),
    longitude: float = Query(..., description="Longitude of search location"),
    radius: Optional[int] = Query(5000, description="Search radius in meters"),
    min_rating: Optional[float] = Query(None, description="Minimum rating"),
    max_price: Optional[float] = Query(None, description="Maximum price"),
    city: Optional[str] = Query(None, description="City filter"),
    country: Optional[str] = Query(None, description="Country filter"),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Search for hotels near a location."""
    query = db.query(Hotel)
    
    # Apply filters
    if city:
        query = query.filter(Hotel.city.ilike(f"%{city}%"))
    if country:
        query = query.filter(Hotel.country.ilike(f"%{country}%"))
    if min_rating:
        query = query.filter(Hotel.rating >= min_rating)
    if max_price:
        query = query.filter(Hotel.price_range_max <= max_price)
    
    hotels = query.all()
    
    # Filter by distance
    nearby_hotels = []
    for hotel in hotels:
        distance = calculate_distance_meters(
            latitude, longitude,
            hotel.latitude, hotel.longitude
        )
        if distance <= radius:
            nearby_hotels.append(hotel)
    
    # Sort by distance
    nearby_hotels.sort(
        key=lambda h: calculate_distance_meters(
            latitude, longitude, h.latitude, h.longitude
        )
    )
    
    return nearby_hotels


@router.get("/{hotel_id}", response_model=HotelResponse)
async def get_hotel(
    hotel_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get hotel details by ID."""
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    
    if not hotel:
        from fastapi import HTTPException, status
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hotel not found"
        )
    
    return hotel

