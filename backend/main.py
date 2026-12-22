
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import Base, engine
from backend.models import Portfolio
from backend.routes.portfolio import router as portfolio_router
from backend.routes.stocks import router as stocks_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize application
app = FastAPI(
    title="StockPulse API",
    description="Backend API for the StockPulse stock market dashboard",
    version="1.0.0"
)


# Allow frontend communication
allowed_origins = os.getenv(
    "FRONTEND_URLS",
    "http://localhost:5173,http://localhost:5174"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[url.strip() for url in allowed_origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register API routes
app.include_router(portfolio_router)
app.include_router(stocks_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to StockPulse API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
