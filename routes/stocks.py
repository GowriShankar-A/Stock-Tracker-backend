from fastapi import APIRouter
from services.finnhub_rest import get_stock_quote
from services.finnhub_ws import stream_trades

router = APIRouter(prefix="/stocks", tags=["stocks"])

@router.get("/quote/{symbol}")
def fetch_quote(symbol: str):
    return get_stock_quote(symbol)

@router.get("/stream/{symbol}")
def start_stream(symbol: str):
    stream_trades(symbol)
    return {"message": f"Started streaming trades for {symbol}"}
