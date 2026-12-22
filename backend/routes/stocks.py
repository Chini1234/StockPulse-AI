
from fastapi import APIRouter, HTTPException, Query

from backend.services.market_data import get_stock_quote
from backend.services.historical_data import get_historical_candles

router = APIRouter(
    prefix="/stocks",
    tags=["Stocks"]
)


# GET CURRENT STOCK QUOTE - FINNHUB
@router.get("/{symbol}/quote")
def stock_quote(symbol: str):
    try:
        return get_stock_quote(symbol)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# GET HISTORICAL STOCK CANDLES - ALPHA VANTAGE
@router.get("/{symbol}/candles")
def stock_candles(
    symbol: str,
    days: int = Query(default=30, ge=1, le=100)
):
    try:
        candles = get_historical_candles(symbol, days)

        if not candles:
            raise HTTPException(
                status_code=404,
                detail="No historical candle data found"
            )

        return {
            "symbol": symbol.upper(),
            "interval": "daily",
            "count": len(candles),
            "candles": candles
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )
