

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import StockData, Company
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class StockService:
    """Service for fetching and processing stock data"""

    DEFAULT_STOCKS = [
        {"symbol": "RELIANCE.NS", "name": "Reliance Industries", "sector": "Energy"},
        {"symbol": "TCS.NS", "name": "Tata Consultancy Services", "sector": "Technology"},
        {"symbol": "INFY.NS", "name": "Infosys", "sector": "Technology"},
        {"symbol": "HDFCBANK.NS", "name": "HDFC Bank", "sector": "Banking"},
        {"symbol": "ICICIBANK.NS", "name": "ICICI Bank", "sector": "Banking"},
        {"symbol": "ITC.NS", "name": "ITC Limited", "sector": "Consumer Goods"},
        {"symbol": "BHARTIARTL.NS", "name": "Bharti Airtel", "sector": "Telecom"},
        {"symbol": "KOTAKBANK.NS", "name": "Kotak Bank", "sector": "Banking"},
        {"symbol": "SBIN.NS", "name": "SBI", "sector": "Banking"},
        {"symbol": "HINDUNILVR.NS", "name": "Hindustan Unilever", "sector": "Consumer Goods"},
    ]

    def __init__(self, db: Session):
        self.db = db

    def fetch_stock_data(self, symbol: str, period: str = "1y"):
        try:
            logger.info(f"Fetching data for {symbol}")
            stock = yf.Ticker(symbol)
            df = stock.history(period=period)

            if df.empty:
                logger.warning(f"No data found for {symbol}")
                return None

            return df
        except Exception as e:
            logger.error(f"Error fetching {symbol}: {e}")
            return None

    def calculate_metrics(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()

        df['daily_return'] = (df['Close'] - df['Open']) / df['Open']
        df['moving_avg_7'] = df['Close'].rolling(window=7).mean()
        df['moving_avg_30'] = df['Close'].rolling(window=30).mean()
        df['volatility'] = df['daily_return'].rolling(window=20).std()
        df['52_week_high'] = df['High'].rolling(window=252).max()
        df['52_week_low'] = df['Low'].rolling(window=252).min()

        df['is_52_week_high'] = (df['Close'] >= df['52_week_high'] * 0.95).astype(int)
        df['is_52_week_low'] = (df['Close'] <= df['52_week_low'] * 1.05).astype(int)

        return df

    def save_to_database(self, symbol: str, df: pd.DataFrame):
        try:
            self.db.query(StockData).filter(StockData.symbol == symbol).delete()

            records = []
            for idx, row in df.iterrows():
                record = StockData(
                    symbol=symbol,
                    date=idx.date(),
                    open=float(row['Open']),
                    high=float(row['High']),
                    low=float(row['Low']),
                    close=float(row['Close']),
                    volume=int(row['Volume']),
                    daily_return=float(row['daily_return']) if pd.notna(row['daily_return']) else None,
                    moving_avg_7=float(row['moving_avg_7']) if pd.notna(row['moving_avg_7']) else None,
                    moving_avg_30=float(row['moving_avg_30']) if pd.notna(row['moving_avg_30']) else None,
                    volatility=float(row['volatility']) if pd.notna(row['volatility']) else None,
                    is_52_week_high=int(row['is_52_week_high']),
                    is_52_week_low=int(row['is_52_week_low'])
                )
                records.append(record)

            self.db.bulk_save_objects(records)
            self.db.commit()
            logger.info(f"Saved {len(records)} records for {symbol}")

        except Exception as e:
            logger.error(f"Error saving {symbol}: {e}")
            self.db.rollback()

    def update_all_stocks(self):
        for stock_info in self.DEFAULT_STOCKS:
            symbol = stock_info['symbol']
            df = self.fetch_stock_data(symbol)

            if df is not None and not df.empty:
                df = self.calculate_metrics(df)
                self.save_to_database(symbol, df)

                company = self.db.query(Company).filter(Company.symbol == symbol).first()
                if not company:
                    company = Company(
                        symbol=symbol,
                        name=stock_info['name'],
                        sector=stock_info['sector']
                    )
                    self.db.add(company)
                    self.db.commit()
            else:
                logger.warning(f"Skipping {symbol}")

        logger.info("All stocks updated successfully!")

    def get_stock_data(self, symbol: str, days: int = 30):
        cutoff_date = datetime.now().date() - timedelta(days=days)

        return self.db.query(StockData).filter(
            StockData.symbol == symbol,
            StockData.date >= cutoff_date
        ).order_by(StockData.date).all()

    def get_top_gainers(self, days: int = 7):
        all_stocks = self.db.query(Company).all()
        performance = []

        for company in all_stocks:
            data = self.get_stock_data(company.symbol, days=days)

            if len(data) >= 2:
                start_price = data[0].close
                end_price = data[-1].close

                returns = (end_price - start_price) / start_price

                performance.append({
                    "symbol": company.symbol,
                    "name": company.name,
                    "returns": returns,
                    "current_price": end_price
                })

        performance.sort(key=lambda x: x['returns'], reverse=True)
        return performance[:10]

    def get_summary(self, symbol: str):
        data = self.db.query(StockData).filter(
            StockData.symbol == symbol
        ).order_by(StockData.date).all()

        if not data:
            return None

        closes = [d.close for d in data]
        highs = [d.high for d in data]
        lows = [d.low for d in data]

        return {
            "symbol": symbol,
            "52_week_high": max(highs[-252:]) if len(highs) >= 252 else max(highs),
            "52_week_low": min(lows[-252:]) if len(lows) >= 252 else min(lows),
            "avg_close": sum(closes[-30:]) / min(30, len(closes)),
            "total_volume": sum([d.volume for d in data[-30:]]),
            "volatility": data[-1].volatility if data[-1].volatility else 0,
            "latest_price": data[-1].close,
            "latest_return": data[-1].daily_return
        }