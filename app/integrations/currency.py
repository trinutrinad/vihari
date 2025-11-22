import httpx
from typing import Optional, Dict
from app.config import settings


async def get_exchange_rate(base_currency: str, target_currency: str) -> Optional[float]:
    """
    Get exchange rate between two currencies.
    Uses ExchangeRate API.
    """
    if base_currency == target_currency:
        return 1.0
    
    if not settings.EXCHANGE_RATE_API_KEY:
        # Fallback: return 1.0 if API not configured
        return 1.0
    
    url = f"{settings.EXCHANGE_RATE_API_URL}/{base_currency}"
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            data = response.json()
            
            if "rates" in data and target_currency in data["rates"]:
                return data["rates"][target_currency]
    except Exception as e:
        print(f"Error getting exchange rate: {e}")
    
    return None


async def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    """Convert amount from one currency to another."""
    rate = await get_exchange_rate(from_currency, to_currency)
    if rate:
        return amount * rate
    return amount  # Fallback: return original amount

