from sqlalchemy import Column, Integer, String, Float, Text, JSON
from sqlalchemy.orm import relationship
from app.database import Base


class Attraction(Base):
    __tablename__ = "attractions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    category = Column(String, nullable=True, index=True)  # landmark, museum, park, etc.
    entry_fee = Column(Float, nullable=True)
    operating_hours = Column(JSON, nullable=True)  # {"monday": "9:00-18:00", ...}
    description = Column(Text, nullable=True)
    images = Column(JSON, nullable=True)  # List of image URLs
    rating = Column(Float, nullable=True)
    phone_number = Column(String, nullable=True)
    website = Column(String, nullable=True)
    city = Column(String, nullable=True, index=True)
    country = Column(String, nullable=True, index=True)

    # Relationships
    reviews = relationship("Review", back_populates="attraction", cascade="all, delete-orphan")

