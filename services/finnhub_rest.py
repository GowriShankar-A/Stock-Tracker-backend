import requests
from core.config import settings

BASE_URL = "https://finnhub.io/api/v1"

def get_stock_quote(symbol: str):
    url = f"{BASE_URL}/quote"
    params = {"symbol": symbol, "token": settings.FINNHUB_API_KEY}
    response = requests.get(url, params=params)
    return response.json()
