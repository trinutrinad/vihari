from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantResponse
from app.utils.dependencies import get_current_active_user
from app.utils.distance import calculate_distance_meters
from app.models.user import User

router = APIRouter(prefix="/api/restaurants", tags=["Restaurants"])


@router.get("/search", response_model=List[RestaurantResponse])
async def search_restaurants(
    latitude: float = Query(..., description="Latitude of search location"),
    longitude: float = Query(..., description="Longitude of search location"),
    radius: Optional[int] = Query(5000, description="Search radius in meters"),
    cuisine_type: Optional[str] = Query(None, description="Cuisine type filter"),
    min_rating: Optional[float] = Query(None, description="Minimum rating"),
    max_price: Optional[float] = Query(None, description="Maximum price"),
    city: Optional[str] = Query(None, description="City filter"),
    country: Optional[str] = Query(None, description="Country filter"),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Search for restaurants near a location."""
    query = db.query(Restaurant)
    
    # Apply filters
    if city:
        query = query.filter(Restaurant.city.ilike(f"%{city}%"))
    if country:
        query = query.filter(Restaurant.country.ilike(f"%{country}%"))
    if cuisine_type:
        query = query.filter(Restaurant.cuisine_type.ilike(f"%{cuisine_type}%"))
    if min_rating:
        query = query.filter(Restaurant.rating >= min_rating)
    if max_price:
        query = query.filter(Restaurant.price_range_max <= max_price)
    
    restaurants = query.all()
    
    # Filter by distance
    nearby_restaurants = []
    for restaurant in restaurants:
        distance = calculate_distance_meters(
            latitude, longitude,
            restaurant.latitude, restaurant.longitude
        )
        if distance <= radius:
            nearby_restaurants.append(restaurant)
    
    # Sort by distance
    nearby_restaurants.sort(
        key=lambda r: calculate_distance_meters(
            latitude, longitude, r.latitude, r.longitude
        )
    )
    
    return nearby_restaurants


@router.get("/{restaurant_id}", response_model=RestaurantResponse)
async def get_restaurant(
    restaurant_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get restaurant details by ID."""
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()
    
    if not restaurant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found"
        )
    
    return restaurant

