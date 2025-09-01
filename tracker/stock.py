from fastapi import APIRouter
from app.graph import app as graph_app

router = APIRouter()

@router.get("/stream/{symbol}")
def stream_stock(symbol: str):
    """
    Trigger LangGraph workflow for live stock streaming
    """
    state = {"symbol": symbol}
    final_state = graph_app.invoke(state)
    return {"symbol": symbol, "trades": final_state["trades"]}
