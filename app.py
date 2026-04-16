from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
import os


from database import get_db, engine, Base
from stock_service import StockService
from models import Company, StockData
import sys

# Get port from environment variable (for Render)
PORT = int(os.getenv("PORT", 8000))

# At the bottom of app.py, add this:
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=PORT)
# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Stock Data Intelligence Dashboard",
    description="A comprehensive stock market data platform with analytics",
    version="1.0.0"
)

# Serve static files for frontend
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
async def startup_event():
    """Initialize data on startup"""
    db = next(get_db())
    service = StockService(db)
    
    # Check if we have data
    company_count = db.query(Company).count()
    if company_count == 0:
        print("🔄 Fetching initial stock data... This may take a moment.")
        service.update_all_stocks()
        print("✅ Data initialization complete!")
    else:
        # Optionally update data (uncomment if you want auto-updates)
        # service.update_all_stocks()
        pass

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the dashboard HTML"""
    with open("static/index.html", "r") as f:
        return f.read()

# API Endpoints

@app.get("/companies", response_model=List[dict])
async def get_companies(db: Session = Depends(get_db)):
    """Returns a list of all available companies"""
    companies = db.query(Company).all()
    return [
        {
            "symbol": c.symbol.replace(".NS", ""),
            "full_symbol": c.symbol,
            "name": c.name,
            "sector": c.sector
        }
        for c in companies
    ]

@app.get("/data/{symbol}")
async def get_stock_data(
    symbol: str, 
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """Returns stock data for the specified symbol"""
    service = StockService(db)
    
    # Add .NS if not present (for NSE stocks)
    if not symbol.endswith(".NS"):
        symbol = f"{symbol}.NS"
    
    data = service.get_stock_data(symbol, days=days)
    
    if not data:
        raise HTTPException(status_code=404, detail="Stock not found")
    
    return [
        {
            "date": d.date.isoformat(),
            "open": d.open,
            "high": d.high,
            "low": d.low,
            "close": d.close,
            "volume": d.volume,
            "daily_return": d.daily_return,
            "moving_avg_7": d.moving_avg_7,
            "moving_avg_30": d.moving_avg_30
        }
        for d in data
    ]

@app.get("/summary/{symbol}")
async def get_summary(symbol: str, db: Session = Depends(get_db)):
    """Returns 52-week high, low, and average close"""
    service = StockService(db)
    
    if not symbol.endswith(".NS"):
        symbol = f"{symbol}.NS"
    
    summary = service.get_summary(symbol)
    
    if not summary:
        raise HTTPException(status_code=404, detail="Stock not found")
    
    return summary

@app.get("/compare")
async def compare_stocks(
    symbol1: str = Query(..., description="First stock symbol"),
    symbol2: str = Query(..., description="Second stock symbol"),
    db: Session = Depends(get_db)
):
    """Compare two stocks' performance"""
    service = StockService(db)
    
    if not symbol1.endswith(".NS"):
        symbol1 = f"{symbol1}.NS"
    if not symbol2.endswith(".NS"):
        symbol2 = f"{symbol2}.NS"
    
    comparison = service.compare_stocks(symbol1, symbol2)
    
    if not comparison:
        raise HTTPException(status_code=404, detail="One or both stocks not found")
    
    return comparison

@app.get("/top-gainers")
async def get_top_gainers(
    days: int = Query(7, ge=1, le=30),
    db: Session = Depends(get_db)
):
    """Get top performing stocks"""
    service = StockService(db)
    return service.get_top_gainers(days=days)

@app.get("/52-week-highs")
async def get_52_week_highs(db: Session = Depends(get_db)):
    """Get stocks at 52-week highs"""
    service = StockService(db)
    return service.get_52_week_highs()

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# Additional creative endpoint: Market Mood Index
@app.get("/market-mood")
async def get_market_mood(db: Session = Depends(get_db)):
    """Calculate a simple market sentiment index"""
    service = StockService(db)
    gainers = service.get_top_gainers(days=5)
    
    if not gainers:
        return {"mood": "Neutral", "index": 50}
    
    # Calculate average return of top 10 gainers
    avg_return = sum(g['returns'] for g in gainers[:5]) / min(5, len(gainers))
    
    # Convert to 0-100 scale (0 = very bearish, 100 = very bullish)
    mood_index = min(100, max(0, 50 + (avg_return * 500)))
    
    if mood_index > 70:
        mood = "Bullish 🐂"
    elif mood_index < 30:
        mood = "Bearish 🐻"
    else:
        mood = "Neutral ➖"
    
    return {
        "mood": mood,
        "index": round(mood_index, 2),
        "avg_gainer_return": round(avg_return * 100, 2),
        "timestamp": datetime.now().isoformat()
    }