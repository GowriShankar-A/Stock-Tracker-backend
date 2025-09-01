from fastapi import FastAPI
from routes import stocks

app = FastAPI(title="Stock Tracker")

app.include_router(stocks.router)

@app.get("/")
def root():
    return {"message": "Stock Tracker API is running 🚀"}
