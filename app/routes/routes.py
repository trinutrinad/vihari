from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.user import User
from app.utils.dependencies import get_current_active_user
from app.integrations.maps import get_route_info, geocode_location
from pydantic import BaseModel

router = APIRouter(prefix="/api/routes", tags=["Routes"])


class RouteRequest(BaseModel):
    source: str
    destination: str
    mode: Optional[str] = "driving"  # driving, walking, transit


class RouteResponse(BaseModel):
    source: str
    destination: str
    distance_km: float
    duration_minutes: float
    polyline: Optional[str] = None
    source_coords: Optional[dict] = None
    destination_coords: Optional[dict] = None


@router.post("/plan", response_model=RouteResponse)
async def plan_route(
    route_request: RouteRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Plan a route from source to destination."""
    try:
        # Geocode source and destination
        source_coords = await geocode_location(route_request.source)
        dest_coords = await geocode_location(route_request.destination)
        
        if not source_coords or not dest_coords:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not geocode one or both locations"
            )
        
        # Get route information
        route_info = await get_route_info(
            source_coords["lat"],
            source_coords["lng"],
            dest_coords["lat"],
            dest_coords["lng"],
            route_request.mode
        )
        
        return RouteResponse(
            source=route_request.source,
            destination=route_request.destination,
            distance_km=route_info.get("distance_km", 0),
            duration_minutes=route_info.get("duration_minutes", 0),
            polyline=route_info.get("polyline"),
            source_coords=source_coords,
            destination_coords=dest_coords
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error planning route: {str(e)}"
        )

