import httpx
from typing import Optional, Dict
from app.config import settings


async def geocode_location(address: str) -> Optional[Dict[str, float]]:
    """
    Geocode an address to get latitude and longitude.
    Uses Google Maps Geocoding API.
    """
    if not settings.GOOGLE_MAPS_API_KEY:
        # Fallback: return None if API key not configured
        return None
    
    url = "https://maps.googleapis.com/maps/api/geocode/json"
    params = {
        "address": address,
        "key": settings.GOOGLE_MAPS_API_KEY
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            data = response.json()
            
            if data["status"] == "OK" and data["results"]:
                location = data["results"][0]["geometry"]["location"]
                return {
                    "lat": location["lat"],
                    "lng": location["lng"],
                    "formatted_address": data["results"][0]["formatted_address"]
                }
    except Exception as e:
        print(f"Error geocoding location: {e}")
    
    return None


async def get_route_info(
    origin_lat: float,
    origin_lng: float,
    dest_lat: float,
    dest_lng: float,
    mode: str = "driving"
) -> Dict:
    """
    Get route information between two points.
    Uses Google Maps Directions API.
    """
    if not settings.GOOGLE_MAPS_API_KEY:
        # Fallback: calculate straight-line distance
        from app.utils.distance import calculate_distance
        distance_km = calculate_distance(origin_lat, origin_lng, dest_lat, dest_lng)
        return {
            "distance_km": distance_km,
            "duration_minutes": distance_km * 1.5,  # Rough estimate
            "polyline": None
        }
    
    url = "https://maps.googleapis.com/maps/api/directions/json"
    params = {
        "origin": f"{origin_lat},{origin_lng}",
        "destination": f"{dest_lat},{dest_lng}",
        "mode": mode,
        "key": settings.GOOGLE_MAPS_API_KEY
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            data = response.json()
            
            if data["status"] == "OK" and data["routes"]:
                route = data["routes"][0]
                leg = route["legs"][0]
                
                distance_km = leg["distance"]["value"] / 1000  # Convert meters to km
                duration_minutes = leg["duration"]["value"] / 60  # Convert seconds to minutes
                polyline = route.get("overview_polyline", {}).get("points")
                
                return {
                    "distance_km": distance_km,
                    "duration_minutes": duration_minutes,
                    "polyline": polyline
                }
    except Exception as e:
        print(f"Error getting route info: {e}")
    
    # Fallback
    from app.utils.distance import calculate_distance
    distance_km = calculate_distance(origin_lat, origin_lng, dest_lat, dest_lng)
    return {
        "distance_km": distance_km,
        "duration_minutes": distance_km * 1.5,
        "polyline": None
    }

