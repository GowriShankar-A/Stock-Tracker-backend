import json
import websocket
import threading
from langgraph.graph import StateGraph, END

API_KEY = "YOUR_API_KEY"  # Or load from .env
WS_URL = f"wss://ws.finnhub.io?token={API_KEY}"

# ---- Step 1: Define the state ----
class StockState(dict):
    symbol: str
    trades: list

# ---- Step 2: Define nodes ----
def connect_websocket(state: StockState) -> StockState:
    trades = []

    def on_message(ws, message):
        data = json.loads(message)
        if "data" in data:
            trades.extend(data["data"])
            print("📈 Live Trade:", data["data"])

    def on_open(ws):
        ws.send(json.dumps({"type": "subscribe", "symbol": state["symbol"]}))

    def run_ws():
        ws = websocket.WebSocketApp(
            WS_URL,
            on_message=on_message,
            on_open=on_open
        )
        ws.run_forever()

    thread = threading.Thread(target=run_ws)
    thread.daemon = True
    thread.start()

    state["trades"] = trades
    return state

def process_trades(state: StockState) -> StockState:
    print(f"✅ Collected {len(state['trades'])} trades for {state['symbol']}")
    return state

# ---- Step 3: Build graph ----
graph = StateGraph(StockState)
graph.add_node("connect_websocket", connect_websocket)
graph.add_node("process_trades", process_trades)
graph.set_entry_point("connect_websocket")
graph.add_edge("connect_websocket", "process_trades")
graph.add_edge("process_trades", END)

app = graph.compile()
