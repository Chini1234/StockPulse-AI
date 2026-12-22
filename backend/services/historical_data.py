
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone

import requests

PROJECT_DIR = Path(__file__).resolve().parents[2]
CACHE_DIR = PROJECT_DIR / "data"
CACHE_FILE = CACHE_DIR / "historical_cache.json"

CACHE_DURATION = timedelta(hours=24)

YAHOO_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{}"


def load_cache():
    if not CACHE_FILE.exists():
        return {}

    try:
        with open(CACHE_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_cache(cache):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    with open(CACHE_FILE, "w") as file:
        json.dump(cache, file, indent=2)


def get_historical_candles(symbol: str, days: int = 30):

    symbol = symbol.upper()
    cache = load_cache()
    cached_data = cache.get(symbol)

    # Check whether saved data is still fresh
    if cached_data:
        fetched_at = datetime.fromisoformat(
            cached_data["fetched_at"]
        )

        if datetime.now(timezone.utc) - fetched_at < CACHE_DURATION:
            print(f"Using cached historical data for {symbol}")
            return cached_data["candles"][-days:]

    try:
        print(f"Fetching historical data for {symbol} from Yahoo Finance")

        response = requests.get(
            YAHOO_URL.format(symbol),
            params={
                "range": "6mo",
                "interval": "1d"
            },
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        result = data["chart"]["result"]

        if not result:
            raise ValueError("No historical stock data found")

        stock_data = result[0]
        timestamps = stock_data["timestamp"]
        prices = stock_data["indicators"]["quote"][0]

        candles = []

        for i, timestamp in enumerate(timestamps):

            open_price = prices["open"][i]
            high_price = prices["high"][i]
            low_price = prices["low"][i]
            close_price = prices["close"][i]
            volume = prices["volume"][i]

            if any(
                value is None
                for value in [
                    open_price,
                    high_price,
                    low_price,
                    close_price,
                    volume
                ]
            ):
                continue

            date = datetime.fromtimestamp(
                timestamp,
                tz=timezone.utc
            ).date().isoformat()

            candles.append({
                "time": date,
                "open": float(open_price),
                "high": float(high_price),
                "low": float(low_price),
                "close": float(close_price),
                "volume": int(volume)
            })

        if not candles:
            raise ValueError("Yahoo Finance returned no usable candles")

        # Save downloaded historical data
        cache[symbol] = {
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "candles": candles
        }

        save_cache(cache)

        print(f"Saved {len(candles)} candles for {symbol}")

        return candles[-days:]

    except (requests.RequestException, ValueError, KeyError, TypeError) as error:

        # Use older saved data if the provider is unavailable
        if cached_data:
            print(f"Using older cached data for {symbol}")
            return cached_data["candles"][-days:]

        raise RuntimeError(
            f"Historical data provider failed: {error}"
        ) from error
