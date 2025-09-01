import json
import threading
import websocket
from core.config import settings

WS_URL = f"wss://ws.finnhub.io?token={settings.FINNHUB_API_KEY}"

def stream_trades(symbol: str):
    def on_message(ws, message):
        data = json.loads(message)
        if "data" in data:
            print("📈 Live Trade:", data["data"])

    def on_open(ws):
        ws.send(json.dumps({"type": "subscribe", "symbol": symbol}))

    def run_ws():
        ws = websocket.WebSocketApp(
            WS_URL, on_message=on_message, on_open=on_open
        )
        ws.run_forever()

    thread = threading.Thread(target=run_ws)
    thread.daemon = True
    thread.start()
