
import requests
from datetime import datetime, timedelta, timezone

from backend.config import FINNHUB_API_KEY


# Finnhub API base URL
BASE_URL = "https://finnhub.io/api/v1"


def get_stock_quote(symbol: str):
    """
    Fetch the latest available stock quote from Finnhub.

    Example:
        get_stock_quote("AAPL")
    """

    if not FINNHUB_API_KEY:
        raise ValueError("Finnhub API key is missing")

    symbol = symbol.strip().upper()

    if not symbol:
        raise ValueError("Stock symbol cannot be empty")

    url = f"{BASE_URL}/quote"

    params = {
        "symbol": symbol,
        "token": FINNHUB_API_KEY
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if "c" not in data or data["c"] == 0:
            raise ValueError(
                f"No valid quote available for {symbol}"
            )

        return {
            "symbol": symbol,
            "current_price": data["c"],
            "change": data["d"],
            "percent_change": data["dp"],
            "high": data["h"],
            "low": data["l"],
            "open": data["o"],
            "previous_close": data["pc"]
        }

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Finnhub quote request failed: {error}"
        ) from error


def get_stock_candles(
    symbol: str,
    resolution: str = "D",
    days: int = 30
):
    """
    Fetch historical stock candle data from Finnhub.

    Supported resolutions include:
        1, 5, 15, 30, 60, D, W, M

    Example:
        get_stock_candles("AAPL", "D", 30)
    """

    if not FINNHUB_API_KEY:
        raise ValueError("Finnhub API key is missing")

    symbol = symbol.strip().upper()

    if not symbol:
        raise ValueError("Stock symbol cannot be empty")

    allowed_resolutions = {
        "1", "5", "15", "30", "60", "D", "W", "M"
    }

    if resolution not in allowed_resolutions:
        raise ValueError("Invalid candle resolution")

    if not isinstance(days, int) or not 1 <= days <= 3650:
        raise ValueError("Days must be an integer between 1 and 3650")

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(days=days)

    url = f"{BASE_URL}/stock/candle"

    params = {
        "symbol": symbol,
        "resolution": resolution,
        "from": int(start_time.timestamp()),
        "to": int(end_time.timestamp()),
        "token": FINNHUB_API_KEY
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        if data.get("s") != "ok":
            return []

        candles = []

        for i in range(len(data["t"])):
            candles.append({
                "time": data["t"][i],
                "open": data["o"][i],
                "high": data["h"][i],
                "low": data["l"][i],
                "close": data["c"][i],
                "volume": data["v"][i]
            })

        return candles

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Finnhub candle request failed: {error}"
        ) from error
