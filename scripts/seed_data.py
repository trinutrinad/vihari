"""
Script to seed sample data into the database.
Run this after setting up the database to populate it with sample hotels, restaurants, and attractions.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models.hotel import Hotel
from app.models.restaurant import Restaurant
from app.models.attraction import Attraction

# Create tables
Base.metadata.create_all(bind=engine)

def seed_data():
    db: Session = SessionLocal()
    
    try:
        # Sample Hotels
        hotels = [
            Hotel(
                name="Grand Hotel",
                address="123 Main Street, New York, NY 10001",
                latitude=40.7128,
                longitude=-74.0060,
                rating=4.5,
                price_range_min=150,
                price_range_max=300,
                amenities=["WiFi", "Pool", "Gym", "Spa", "Restaurant"],
                description="Luxury hotel in the heart of the city",
                city="New York",
                country="USA"
            ),
            Hotel(
                name="Beachside Resort",
                address="456 Ocean Drive, Miami, FL 33139",
                latitude=25.7617,
                longitude=-80.1918,
                rating=4.2,
                price_range_min=200,
                price_range_max=400,
                amenities=["WiFi", "Pool", "Beach Access", "Restaurant", "Bar"],
                description="Beautiful beachfront resort",
                city="Miami",
                country="USA"
            ),
            Hotel(
                name="Mountain View Inn",
                address="789 Mountain Road, Denver, CO 80202",
                latitude=39.7392,
                longitude=-104.9903,
                rating=4.0,
                price_range_min=100,
                price_range_max=200,
                amenities=["WiFi", "Parking", "Restaurant"],
                description="Cozy inn with mountain views",
                city="Denver",
                country="USA"
            ),
        ]
        
        # Sample Restaurants
        restaurants = [
            Restaurant(
                name="The Gourmet Kitchen",
                address="321 Food Street, New York, NY 10001",
                latitude=40.7589,
                longitude=-73.9851,
                cuisine_type="Italian",
                price_range_min=30,
                price_range_max=80,
                rating=4.7,
                operating_hours={
                    "monday": "11:00-22:00",
                    "tuesday": "11:00-22:00",
                    "wednesday": "11:00-22:00",
                    "thursday": "11:00-22:00",
                    "friday": "11:00-23:00",
                    "saturday": "11:00-23:00",
                    "sunday": "12:00-21:00"
                },
                city="New York",
                country="USA"
            ),
            Restaurant(
                name="Sushi Master",
                address="654 Sushi Avenue, Miami, FL 33139",
                latitude=25.7907,
                longitude=-80.1300,
                cuisine_type="Japanese",
                price_range_min=40,
                price_range_max=100,
                rating=4.5,
                operating_hours={
                    "monday": "17:00-23:00",
                    "tuesday": "17:00-23:00",
                    "wednesday": "17:00-23:00",
                    "thursday": "17:00-23:00",
                    "friday": "17:00-24:00",
                    "saturday": "17:00-24:00",
                    "sunday": "17:00-22:00"
                },
                city="Miami",
                country="USA"
            ),
            Restaurant(
                name="BBQ House",
                address="987 Grill Road, Denver, CO 80202",
                latitude=39.7508,
                longitude=-104.9966,
                cuisine_type="American",
                price_range_min=20,
                price_range_max=50,
                rating=4.3,
                operating_hours={
                    "monday": "11:00-21:00",
                    "tuesday": "11:00-21:00",
                    "wednesday": "11:00-21:00",
                    "thursday": "11:00-21:00",
                    "friday": "11:00-22:00",
                    "saturday": "11:00-22:00",
                    "sunday": "12:00-20:00"
                },
                city="Denver",
                country="USA"
            ),
        ]
        
        # Sample Attractions
        attractions = [
            Attraction(
                name="Statue of Liberty",
                address="Liberty Island, New York, NY 10004",
                latitude=40.6892,
                longitude=-74.0445,
                category="landmark",
                entry_fee=24.00,
                rating=4.8,
                description="Iconic symbol of freedom and democracy",
                operating_hours={
                    "monday": "9:00-17:00",
                    "tuesday": "9:00-17:00",
                    "wednesday": "9:00-17:00",
                    "thursday": "9:00-17:00",
                    "friday": "9:00-17:00",
                    "saturday": "9:00-17:00",
                    "sunday": "9:00-17:00"
                },
                city="New York",
                country="USA"
            ),
            Attraction(
                name="South Beach",
                address="South Beach, Miami Beach, FL 33139",
                latitude=25.7907,
                longitude=-80.1300,
                category="beach",
                entry_fee=0.00,
                rating=4.6,
                description="Famous beach with beautiful sand and clear water",
                operating_hours={"monday": "24/7"},
                city="Miami",
                country="USA"
            ),
            Attraction(
                name="Red Rocks Amphitheatre",
                address="18300 W Alameda Pkwy, Morrison, CO 80465",
                latitude=39.6654,
                longitude=-105.2057,
                category="entertainment",
                entry_fee=35.00,
                rating=4.9,
                description="Natural amphitheatre and concert venue",
                operating_hours={
                    "monday": "8:00-19:00",
                    "tuesday": "8:00-19:00",
                    "wednesday": "8:00-19:00",
                    "thursday": "8:00-19:00",
                    "friday": "8:00-19:00",
                    "saturday": "8:00-19:00",
                    "sunday": "8:00-19:00"
                },
                city="Denver",
                country="USA"
            ),
        ]
        
        # Add to database
        print("Seeding hotels...")
        for hotel in hotels:
            db.add(hotel)
        
        print("Seeding restaurants...")
        for restaurant in restaurants:
            db.add(restaurant)
        
        print("Seeding attractions...")
        for attraction in attractions:
            db.add(attraction)
        
        db.commit()
        print("✅ Sample data seeded successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()

