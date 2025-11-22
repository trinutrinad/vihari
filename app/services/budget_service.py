from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from app.schemas.budget import BudgetResponse, BudgetBreakdown
from app.models.hotel import Hotel
from app.models.restaurant import Restaurant
from app.models.attraction import Attraction
from app.integrations.maps import geocode_location
from app.integrations.currency import convert_currency
from app.utils.distance import calculate_distance


async def estimate_budget(
    source_location: str,
    destination_location: str,
    start_date: Optional[datetime],
    end_date: Optional[datetime],
    currency: str,
    db: Session
) -> BudgetResponse:
    """
    Estimate budget for a trip based on source and destination.
    """
    # Geocode locations
    source_coords = await geocode_location(source_location)
    dest_coords = await geocode_location(destination_location)
    
    if not source_coords or not dest_coords:
        raise ValueError("Could not geocode locations")
    
    # Calculate trip duration in days
    days = 1
    if start_date and end_date:
        delta = end_date - start_date
        days = max(1, delta.days)
    
    # Estimate transportation cost
    distance_km = calculate_distance(
        source_coords["lat"], source_coords["lng"],
        dest_coords["lat"], dest_coords["lng"]
    )
    transport_cost = distance_km * 0.5  # Rough estimate: $0.5 per km
    
    # Estimate accommodation cost (average hotel price per night)
    hotel_query = db.query(Hotel).filter(
        Hotel.latitude.between(dest_coords["lat"] - 0.1, dest_coords["lat"] + 0.1),
        Hotel.longitude.between(dest_coords["lng"] - 0.1, dest_coords["lng"] + 0.1)
    )
    
    hotels = hotel_query.limit(10).all()
    accommodation_cost = 0
    if hotels:
        avg_price = sum(
            (h.price_range_min or 50) + (h.price_range_max or 100) / 2 
            for h in hotels
        ) / len(hotels)
        accommodation_cost = avg_price * days
    else:
        accommodation_cost = 75 * days  # Default: $75 per night
    
    # Estimate food cost (average restaurant price per day)
    restaurant_query = db.query(Restaurant).filter(
        Restaurant.latitude.between(dest_coords["lat"] - 0.1, dest_coords["lat"] + 0.1),
        Restaurant.longitude.between(dest_coords["lng"] - 0.1, dest_coords["lng"] + 0.1)
    )
    
    restaurants = restaurant_query.limit(10).all()
    food_cost = 0
    if restaurants:
        avg_price = sum(
            (r.price_range_min or 10) + (r.price_range_max or 30) / 2 
            for r in restaurants
        ) / len(restaurants)
        food_cost = avg_price * 3 * days  # 3 meals per day
    else:
        food_cost = 50 * days  # Default: $50 per day
    
    # Estimate attractions cost
    attraction_query = db.query(Attraction).filter(
        Attraction.latitude.between(dest_coords["lat"] - 0.1, dest_coords["lat"] + 0.1),
        Attraction.longitude.between(dest_coords["lng"] - 0.1, dest_coords["lng"] + 0.1)
    )
    
    attractions = attraction_query.limit(5).all()
    attractions_cost = sum(a.entry_fee or 10 for a in attractions)
    
    # Miscellaneous (10% of total)
    base_total = transport_cost + accommodation_cost + food_cost + attractions_cost
    miscellaneous_cost = base_total * 0.1
    
    # Convert to target currency if needed
    if currency != "USD":
        transport_cost = await convert_currency(transport_cost, "USD", currency)
        accommodation_cost = await convert_currency(accommodation_cost, "USD", currency)
        food_cost = await convert_currency(food_cost, "USD", currency)
        attractions_cost = await convert_currency(attractions_cost, "USD", currency)
        miscellaneous_cost = await convert_currency(miscellaneous_cost, "USD", currency)
    
    total = transport_cost + accommodation_cost + food_cost + attractions_cost + miscellaneous_cost
    
    breakdown = BudgetBreakdown(
        transport=round(transport_cost, 2),
        accommodation=round(accommodation_cost, 2),
        food=round(food_cost, 2),
        attractions=round(attractions_cost, 2),
        miscellaneous=round(miscellaneous_cost, 2),
        total=round(total, 2),
        currency=currency
    )
    
    return BudgetResponse(
        trip_id=None,
        breakdown=breakdown,
        items=[],
        estimated_total=round(total, 2),
        actual_total=None,
        currency=currency
    )

