# from sqlalchemy import create_engine, Column, String, Float, Integer, Date
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker
# import os

# # Create data directory if it doesn't exist
# os.makedirs("data", exist_ok=True)

# # SQLite database URL
# DATABASE_URL = "sqlite:///./data/stocks.db"

# engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import pathlib

def get_database_path():
    """Get a writable database path for the current environment"""
    
    # For Render.com
    if os.environ.get('RENDER'):
        return "/tmp/stocks.db"
    
    # For Railway.app
    if os.environ.get('RAILWAY'):
        return "/tmp/stocks.db"
    
    # For PythonAnywhere
    if os.environ.get('PYTHONANYWHERE_DOMAIN'):
        home = os.path.expanduser("~")
        db_dir = os.path.join(home, "stock_data")
        os.makedirs(db_dir, exist_ok=True)
        return os.path.join(db_dir, "stocks.db")
    
    # Local development
    data_dir = pathlib.Path("./data")
    data_dir.mkdir(exist_ok=True)
    return str(data_dir / "stocks.db")

DATABASE_URL = f"sqlite:///{get_database_path()}"

# Create engine with proper settings for deployment
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False},
    pool_size=5,
    max_overflow=10
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()