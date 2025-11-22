from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.attraction import Attraction
from app.schemas.attraction import AttractionResponse
from app.utils.dependencies import get_current_active_user
from app.utils.distance import calculate_distance_meters
from app.models.user import User

router = APIRouter(prefix="/api/attractions", tags=["Attractions"])


@router.get("/search", response_model=List[AttractionResponse])
async def search_attractions(
    latitude: float = Query(..., description="Latitude of search location"),
    longitude: float = Query(..., description="Longitude of search location"),
    radius: Optional[int] = Query(10000, description="Search radius in meters"),
    category: Optional[str] = Query(None, description="Category filter"),
    city: Optional[str] = Query(None, description="City filter"),
    country: Optional[str] = Query(None, description="Country filter"),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Search for attractions near a location."""
    query = db.query(Attraction)
    
    # Apply filters
    if city:
        query = query.filter(Attraction.city.ilike(f"%{city}%"))
    if country:
        query = query.filter(Attraction.country.ilike(f"%{country}%"))
    if category:
        query = query.filter(Attraction.category.ilike(f"%{category}%"))
    
    attractions = query.all()
    
    # Filter by distance
    nearby_attractions = []
    for attraction in attractions:
        distance = calculate_distance_meters(
            latitude, longitude,
            attraction.latitude, attraction.longitude
        )
        if distance <= radius:
            nearby_attractions.append(attraction)
    
    # Sort by distance
    nearby_attractions.sort(
        key=lambda a: calculate_distance_meters(
            latitude, longitude, a.latitude, a.longitude
        )
    )
    
    return nearby_attractions


@router.get("/{attraction_id}", response_model=AttractionResponse)
async def get_attraction(
    attraction_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get attraction details by ID."""
    attraction = db.query(Attraction).filter(Attraction.id == attraction_id).first()
    
    if not attraction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attraction not found"
        )
    
    return attraction

