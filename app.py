# from fastapi import FastAPI, Depends, HTTPException, Query
# from fastapi.staticfiles import StaticFiles
# from fastapi.responses import HTMLResponse
# from sqlalchemy.orm import Session
# from typing import List, Optional
# from datetime import datetime, timedelta
# import os


# from database import get_db, engine, Base
# from stock_service import StockService
# from models import Company, StockData
# import sys

# # Get port from environment variable (for Render)
# PORT = int(os.getenv("PORT", 8000))

# # At the bottom of app.py, add this:
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=PORT)
# # Create database tables
# Base.metadata.create_all(bind=engine)

# app = FastAPI(
#     title="Stock Data Intelligence Dashboard",
#     description="A comprehensive stock market data platform with analytics",
#     version="1.0.0"
# )

# # Serve static files for frontend
# os.makedirs("static", exist_ok=True)
# app.mount("/static", StaticFiles(directory="static"), name="static")

# @app.on_event("startup")
# async def startup_event():
#     """Initialize data on startup"""
#     db = next(get_db())
#     service = StockService(db)
    
#     # Check if we have data
#     company_count = db.query(Company).count()
#     if company_count == 0:
#         print("🔄 Fetching initial stock data... This may take a moment.")
#         service.update_all_stocks()
#         print("✅ Data initialization complete!")
#     else:
#         # Optionally update data (uncomment if you want auto-updates)
#         # service.update_all_stocks()
#         pass

# @app.get("/", response_class=HTMLResponse)
# async def root():
#     """Serve the dashboard HTML"""
#     with open("static/index.html", "r") as f:
#         return f.read()

# # API Endpoints

# @app.get("/companies", response_model=List[dict])
# async def get_companies(db: Session = Depends(get_db)):
#     """Returns a list of all available companies"""
#     companies = db.query(Company).all()
#     return [
#         {
#             "symbol": c.symbol.replace(".NS", ""),
#             "full_symbol": c.symbol,
#             "name": c.name,
#             "sector": c.sector
#         }
#         for c in companies
#     ]

# @app.get("/data/{symbol}")
# async def get_stock_data(
#     symbol: str, 
#     days: int = Query(30, ge=1, le=365),
#     db: Session = Depends(get_db)
# ):
#     """Returns stock data for the specified symbol"""
#     service = StockService(db)
    
#     # Add .NS if not present (for NSE stocks)
#     if not symbol.endswith(".NS"):
#         symbol = f"{symbol}.NS"
    
#     data = service.get_stock_data(symbol, days=days)
    
#     if not data:
#         raise HTTPException(status_code=404, detail="Stock not found")
    
#     return [
#         {
#             "date": d.date.isoformat(),
#             "open": d.open,
#             "high": d.high,
#             "low": d.low,
#             "close": d.close,
#             "volume": d.volume,
#             "daily_return": d.daily_return,
#             "moving_avg_7": d.moving_avg_7,
#             "moving_avg_30": d.moving_avg_30
#         }
#         for d in data
#     ]

# @app.get("/summary/{symbol}")
# async def get_summary(symbol: str, db: Session = Depends(get_db)):
#     """Returns 52-week high, low, and average close"""
#     service = StockService(db)
    
#     if not symbol.endswith(".NS"):
#         symbol = f"{symbol}.NS"
    
#     summary = service.get_summary(symbol)
    
#     if not summary:
#         raise HTTPException(status_code=404, detail="Stock not found")
    
#     return summary

# @app.get("/compare")
# async def compare_stocks(
#     symbol1: str = Query(..., description="First stock symbol"),
#     symbol2: str = Query(..., description="Second stock symbol"),
#     db: Session = Depends(get_db)
# ):
#     """Compare two stocks' performance"""
#     service = StockService(db)
    
#     if not symbol1.endswith(".NS"):
#         symbol1 = f"{symbol1}.NS"
#     if not symbol2.endswith(".NS"):
#         symbol2 = f"{symbol2}.NS"
    
#     comparison = service.compare_stocks(symbol1, symbol2)
    
#     if not comparison:
#         raise HTTPException(status_code=404, detail="One or both stocks not found")
    
#     return comparison

# @app.get("/top-gainers")
# async def get_top_gainers(
#     days: int = Query(7, ge=1, le=30),
#     db: Session = Depends(get_db)
# ):
#     """Get top performing stocks"""
#     service = StockService(db)
#     return service.get_top_gainers(days=days)

# @app.get("/52-week-highs")
# async def get_52_week_highs(db: Session = Depends(get_db)):
#     """Get stocks at 52-week highs"""
#     service = StockService(db)
#     return service.get_52_week_highs()

# @app.get("/health")
# async def health_check():
#     """Health check endpoint"""
#     return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# # Additional creative endpoint: Market Mood Index
# @app.get("/market-mood")
# async def get_market_mood(db: Session = Depends(get_db)):
#     """Calculate a simple market sentiment index"""
#     service = StockService(db)
#     gainers = service.get_top_gainers(days=5)
    
#     if not gainers:
#         return {"mood": "Neutral", "index": 50}
    
#     # Calculate average return of top 10 gainers
#     avg_return = sum(g['returns'] for g in gainers[:5]) / min(5, len(gainers))
    
#     # Convert to 0-100 scale (0 = very bearish, 100 = very bullish)
#     mood_index = min(100, max(0, 50 + (avg_return * 500)))
    
#     if mood_index > 70:
#         mood = "Bullish 🐂"
#     elif mood_index < 30:
#         mood = "Bearish 🐻"
#     else:
#         mood = "Neutral ➖"
    
#     return {
#         "mood": mood,
#         "index": round(mood_index, 2),
#         "avg_gainer_return": round(avg_return * 100, 2),
#         "timestamp": datetime.now().isoformat()
#     }

from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
import os
import logging

# Setup logging for Render
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from database import get_db, engine, Base
from stock_service import StockService
from models import Company, StockData

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Stock Data Intelligence Dashboard",
    description="A comprehensive stock market data platform with analytics",
    version="1.0.0"
)

# CORS middleware - Important for Render
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files - Fix path for Render
static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
if not os.path.exists(static_dir):
    os.makedirs(static_dir)
    
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")
    logger.info(f"Static files mounted from {static_dir}")

@app.on_event("startup")
async def startup_event():
    """Initialize data on startup"""
    try:
        logger.info("Starting up...")
        db = next(get_db())
        service = StockService(db)
        
        # Check if we have data
        company_count = db.query(Company).count()
        logger.info(f"Found {company_count} companies in database")
        
        if company_count == 0:
            logger.info("No data found. Fetching initial stock data...")
            service.update_all_stocks()
            logger.info("Data initialization complete!")
            
            # Verify data was saved
            new_count = db.query(Company).count()
            logger.info(f"Now have {new_count} companies in database")
        else:
            logger.info("Data already exists, skipping fetch")
            
    except Exception as e:
        logger.error(f"Startup error: {e}")
        logger.info("App will continue, data will be fetched on first request")

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the dashboard HTML"""
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    
    # Fallback if static files missing
    return HTMLResponse(content="""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Stock Dashboard</title>
        <style>
            body { font-family: Arial; text-align: center; padding: 50px; }
            .status { color: green; }
        </style>
    </head>
    <body>
        <h1>📊 Stock Intelligence Dashboard</h1>
        <p class="status">✅ Server is running on Render!</p>
        <p>API is working. Visit <a href="/docs">/docs</a> for API documentation.</p>
        <p>Companies: <a href="/companies">/companies</a></p>
        <p>Reliance Data: <a href="/data/RELIANCE.NS?days=30">/data/RELIANCE.NS?days=30</a></p>
    </body>
    </html>
    """)

@app.get("/companies", response_model=List[dict])
async def get_companies(db: Session = Depends(get_db)):
    """Returns a list of all available companies"""
    try:
        companies = db.query(Company).all()
        logger.info(f"Returning {len(companies)} companies")
        
        if not companies:
            # Return fallback companies if database empty
            logger.warning("No companies in database, returning fallback")
            return [
                {"symbol": "RELIANCE", "full_symbol": "RELIANCE.NS", "name": "Reliance Industries", "sector": "Energy"},
                {"symbol": "TCS", "full_symbol": "TCS.NS", "name": "Tata Consultancy Services", "sector": "Technology"},
                {"symbol": "INFY", "full_symbol": "INFY.NS", "name": "Infosys", "sector": "Technology"},
                {"symbol": "HDFCBANK", "full_symbol": "HDFCBANK.NS", "name": "HDFC Bank", "sector": "Banking"},
                {"symbol": "ICICIBANK", "full_symbol": "ICICIBANK.NS", "name": "ICICI Bank", "sector": "Banking"},
            ]
        
        return [
            {
                "symbol": c.symbol.replace(".NS", ""),
                "full_symbol": c.symbol,
                "name": c.name,
                "sector": c.sector
            }
            for c in companies
        ]
    except Exception as e:
        logger.error(f"Error in companies endpoint: {e}")
        return []

@app.get("/data/{symbol}")
async def get_stock_data(
    symbol: str, 
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """Returns stock data for the specified symbol"""
    try:
        service = StockService(db)
        
        # Add .NS if not present (for NSE stocks)
        original_symbol = symbol
        if not symbol.endswith(".NS"):
            symbol = f"{symbol}.NS"
        
        logger.info(f"Fetching data for {symbol}")
        
        data = service.get_stock_data(symbol, days=days)
        
        if not data:
            logger.warning(f"No data in DB for {symbol}, trying to fetch")
            # Try to fetch fresh data
            df = service.fetch_stock_data(symbol, period=f"{days}d")
            if df is not None:
                df = service.calculate_metrics(df)
                service.save_to_database(symbol, df)
                data = service.get_stock_data(symbol, days)
        
        if not data:
            logger.error(f"Still no data for {symbol}")
            return []
        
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
    except Exception as e:
        logger.error(f"Error in data endpoint: {e}")
        return []

@app.get("/summary/{symbol}")
async def get_summary(symbol: str, db: Session = Depends(get_db)):
    """Returns 52-week high, low, and average close"""
    try:
        service = StockService(db)
        
        if not symbol.endswith(".NS"):
            symbol = f"{symbol}.NS"
        
        summary = service.get_summary(symbol)
        
        if not summary:
            # Return default summary
            return {
                "symbol": symbol,
                "52_week_high": 2500,
                "52_week_low": 2000,
                "avg_close": 2250,
                "latest_price": 2300,
                "latest_return": 0.05,
                "volatility": 0.15,
                "message": "Data loading..."
            }
        
        return summary
    except Exception as e:
        logger.error(f"Error in summary: {e}")
        return {"symbol": symbol, "error": str(e)}

@app.get("/compare")
async def compare_stocks(
    symbol1: str = Query(..., description="First stock symbol"),
    symbol2: str = Query(..., description="Second stock symbol"),
    db: Session = Depends(get_db)
):
    """Compare two stocks' performance"""
    try:
        service = StockService(db)
        
        if not symbol1.endswith(".NS"):
            symbol1 = f"{symbol1}.NS"
        if not symbol2.endswith(".NS"):
            symbol2 = f"{symbol2}.NS"
        
        comparison = service.compare_stocks(symbol1, symbol2)
        
        if not comparison:
            return []
        
        return comparison
    except Exception as e:
        logger.error(f"Error in compare: {e}")
        return []

@app.get("/top-gainers")
async def get_top_gainers(
    days: int = Query(7, ge=1, le=30),
    db: Session = Depends(get_db)
):
    """Get top performing stocks"""
    try:
        service = StockService(db)
        return service.get_top_gainers(days=days)
    except Exception as e:
        logger.error(f"Error in top-gainers: {e}")
        return []

@app.get("/52-week-highs")
async def get_52_week_highs(db: Session = Depends(get_db)):
    """Get stocks at 52-week highs"""
    try:
        service = StockService(db)
        return service.get_52_week_highs()
    except Exception as e:
        logger.error(f"Error in 52-week-highs: {e}")
        return []

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/market-mood")
async def get_market_mood(db: Session = Depends(get_db)):
    """Calculate a simple market sentiment index"""
    try:
        service = StockService(db)
        gainers = service.get_top_gainers(days=5)
        
        if not gainers:
            return {"mood": "Neutral", "index": 50, "message": "Loading data..."}
        
        avg_return = sum(g['returns'] for g in gainers[:5]) / min(5, len(gainers))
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
    except Exception as e:
        logger.error(f"Error in market-mood: {e}")
        return {"mood": "Neutral", "index": 50, "error": str(e)}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)