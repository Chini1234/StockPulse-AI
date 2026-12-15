import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read Finnhub API key
FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")

# Read database URL
DATABASE_URL = os.getenv("DATABASE_URL")

# Application environment
ENVIRONMENT = os.getenv(
    "ENVIRONMENT",
    "development"
)
