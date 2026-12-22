
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func

from backend.database import Base


class Portfolio(Base):
    # Name of the PostgreSQL table
    __tablename__ = "portfolio"

    # Unique ID for every holding
    id = Column(Integer, primary_key=True, index=True)

    # Stock ticker symbol, e.g. AAPL, MSFT
    symbol = Column(String(20), nullable=False, index=True)

    # Number of shares purchased
    quantity = Column(Float, nullable=False)

    # Price per share at the time of purchase
    entry_price = Column(Float, nullable=False)

    # Date and time when the record was created
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
