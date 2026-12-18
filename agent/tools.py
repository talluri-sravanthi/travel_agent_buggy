import httpx
from langchain_core.tools import tool

from .config import HOTEL_API_URL, WEATHER_API_URL

CITY_COORDS = {"goa": (15.49, 73.82), "jaipur": (26.91, 75.79), "manali": (32.24, 77.19)}


async def fetch_weather(city: str) -> dict:
    lat, lon = CITY_COORDS[city.lower()]
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(WEATHER_API_URL, params={"latitude": lat, "longitude": lon, "daily": "temperature_2m_max"})
        resp.raise_for_status()
        return resp.json()


@tool
def weather(city: str) -> str:
    """Current weather forecast for a city."""
    data = fetch_weather(city)
    return f"Max temperatures: {data['daily']['temperature_2m_max']}"


@tool
def hotel_price(city: str, nights: int) -> float:
    """Average hotel price per night in INR multiplied by the number of nights."""
    resp = httpx.get(HOTEL_API_URL, params={"city": city}, timeout=10)
    resp.raise_for_status()
    return resp.json()["avg_price"] * nights
