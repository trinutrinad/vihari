from sqlalchemy import Column, Integer, String, Float, JSON
from app.database import Base


class CurrencyExchange(Base):
    __tablename__ = "currency_exchanges"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    supported_currencies = Column(JSON, nullable=True)  # ["USD", "EUR", "INR", ...]
    operating_hours = Column(JSON, nullable=True)  # {"monday": "9:00-18:00", ...}
    phone_number = Column(String, nullable=True)
    city = Column(String, nullable=True, index=True)
    country = Column(String, nullable=True, index=True)

