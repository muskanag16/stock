# from sqlalchemy import Column, String, Float, Integer, Date, Index
# from database import Base
# from datetime import date

# class StockData(Base):
#     __tablename__ = "stock_data"
    
#     id = Column(Integer, primary_key=True, index=True)
#     symbol = Column(String(10), nullable=False)
#     date = Column(Date, nullable=False)
#     open = Column(Float, nullable=False)
#     high = Column(Float, nullable=False)
#     low = Column(Float, nullable=False)
#     close = Column(Float, nullable=False)
#     volume = Column(Integer, nullable=False)
    
#     # Calculated metrics
#     daily_return = Column(Float)
#     moving_avg_7 = Column(Float)
#     moving_avg_30 = Column(Float)
#     volatility = Column(Float)
#     is_52_week_high = Column(Integer, default=0)
#     is_52_week_low = Column(Integer, default=0)
    
#     # Composite index for faster queries
#     __table_args__ = (
#         Index('idx_symbol_date', 'symbol', 'date'),
#     )

# class Company(Base):
#     __tablename__ = "companies"
    
#     id = Column(Integer, primary_key=True)
#     symbol = Column(String(10), unique=True, nullable=False)
#     name = Column(String(100))
#     sector = Column(String(50))



from sqlalchemy import Column, String, Float, Integer, Date, Index
from database import Base
from datetime import date

class StockData(Base):
    __tablename__ = "stock_data"
    
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String(10), nullable=False)
    date = Column(Date, nullable=False)
    open = Column(Float, nullable=False)
    high = Column(Float, nullable=False)
    low = Column(Float, nullable=False)
    close = Column(Float, nullable=False)
    volume = Column(Integer, nullable=False)
    
    # Calculated metrics
    daily_return = Column(Float)
    moving_avg_7 = Column(Float)
    moving_avg_30 = Column(Float)
    volatility = Column(Float)
    is_52_week_high = Column(Integer, default=0)
    is_52_week_low = Column(Integer, default=0)
    
    __table_args__ = (
        Index('idx_symbol_date', 'symbol', 'date'),
    )

class Company(Base):
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True)
    symbol = Column(String(10), unique=True, nullable=False)
    name = Column(String(100))
    sector = Column(String(50))