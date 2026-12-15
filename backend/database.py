from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from backend.config import DATABASE_URL

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from .env")

# Connect Python to PostgreSQL
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database tables
class Base(DeclarativeBase):
    pass


# Database session provider
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
