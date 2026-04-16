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


from sqlalchemy import create_engine, Column, String, Float, Integer, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import pathlib

def get_database_path():
    """Get writable database path for Render deployment"""
    
    # For Render.com - use /tmp directory (writable)
    if os.environ.get('RENDER'):
        db_path = "/tmp/stocks.db"
        print(f"Using Render database path: {db_path}")
        return db_path
    
    # For Railway.app
    if os.environ.get('RAILWAY'):
        db_path = "/tmp/stocks.db"
        return db_path
    
    # For local development
    data_dir = pathlib.Path("./data")
    data_dir.mkdir(exist_ok=True)
    db_path = str(data_dir / "stocks.db")
    print(f"Using local database path: {db_path}")
    return db_path

# SQLite database URL
DATABASE_URL = f"sqlite:///{get_database_path()}"

print(f"Database URL: {DATABASE_URL}")

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False},
    pool_size=10,
    max_overflow=20
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()