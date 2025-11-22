from sqlalchemy import Column, Integer, String, Float, Text, JSON
from sqlalchemy.orm import relationship
from app.database import Base


class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    cuisine_type = Column(String, nullable=True, index=True)
    price_range_min = Column(Float, nullable=True)
    price_range_max = Column(Float, nullable=True)
    rating = Column(Float, nullable=True)
    operating_hours = Column(JSON, nullable=True)  # {"monday": "9:00-22:00", ...}
    menu_url = Column(String, nullable=True)
    images = Column(JSON, nullable=True)  # List of image URLs
    phone_number = Column(String, nullable=True)
    website = Column(String, nullable=True)
    city = Column(String, nullable=True, index=True)
    country = Column(String, nullable=True, index=True)

    # Relationships
    reviews = relationship("Review", back_populates="restaurant", cascade="all, delete-orphan")

