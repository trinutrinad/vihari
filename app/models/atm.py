from sqlalchemy import Column, Integer, String, Float, JSON
from app.database import Base


class ATM(Base):
    __tablename__ = "atms"

    id = Column(Integer, primary_key=True, index=True)
    bank_name = Column(String, nullable=False, index=True)
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    supported_cards = Column(JSON, nullable=True)  # ["Visa", "Mastercard", "Amex"]
    operating_hours = Column(JSON, nullable=True)  # {"monday": "24/7", ...}
    city = Column(String, nullable=True, index=True)
    country = Column(String, nullable=True, index=True)

