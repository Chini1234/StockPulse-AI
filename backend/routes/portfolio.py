
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.portfolio import Portfolio
from backend.models.schemas import PortfolioCreate, PortfolioResponse
from backend.services.market_data import get_stock_quote

router = APIRouter(
    prefix="/portfolio",
    tags=["Portfolio"]
)


# ADD A NEW STOCK HOLDING
@router.post("/", response_model=PortfolioResponse)
def add_stock(
    stock: PortfolioCreate,
    db: Session = Depends(get_db)
):
    new_stock = Portfolio(
        symbol=stock.symbol.strip().upper(),
        quantity=stock.quantity,
        entry_price=stock.entry_price
    )

    db.add(new_stock)
    db.commit()
    db.refresh(new_stock)

    return new_stock


# GET ALL STOCK HOLDINGS
@router.get("/", response_model=list[PortfolioResponse])
def get_portfolio(db: Session = Depends(get_db)):
    stocks = db.query(Portfolio).all()
    return stocks


# GET PORTFOLIO SUMMARY

# GET PORTFOLIO SUMMARY
@router.get("/summary")
def get_portfolio_summary(db: Session = Depends(get_db)):

    # Get all holdings from PostgreSQL
    stocks = db.query(Portfolio).all()

    total_holdings = len(stocks)

    total_shares = sum(
        stock.quantity for stock in stocks
    )

    total_investment = 0.0
    current_portfolio_value = 0.0
    todays_gain = 0.0
    investment_by_stock = {}

    # Calculate portfolio metrics using market quotes
    for stock in stocks:

        symbol = stock.symbol.upper()
        quantity = stock.quantity
        entry_price = stock.entry_price

        investment = quantity * entry_price
        total_investment += investment

        investment_by_stock[symbol] = (
            investment_by_stock.get(symbol, 0) + investment
        )

        # Fetch latest available market quote
        quote = get_stock_quote(symbol)

        current_price = quote["current_price"]
        daily_change = quote["change"]

        current_value = quantity * current_price
        current_portfolio_value += current_value

        # Today's change in value of these shares
        todays_gain += quantity * daily_change

    overall_profit_loss = (
        current_portfolio_value - total_investment
    )

    overall_profit_loss_percent = (
        (overall_profit_loss / total_investment) * 100
        if total_investment > 0 else 0
    )

    return {
        "total_holdings": total_holdings,
        "total_shares": round(total_shares, 2),
        "total_investment": round(total_investment, 2),
        "current_portfolio_value": round(current_portfolio_value, 2),
        "todays_gain": round(todays_gain, 2),
        "overall_profit_loss": round(overall_profit_loss, 2),
        "overall_profit_loss_percent": round(
            overall_profit_loss_percent, 2
        ),
        "investment_by_stock": {
            symbol: round(amount, 2)
            for symbol, amount in investment_by_stock.items()
        }
    }


    # Fetch all stock holdings from PostgreSQL
    stocks = db.query(Portfolio).all()

    # Count the number of holdings
    total_holdings = len(stocks)

    # Calculate total shares
    total_shares = sum(
        stock.quantity for stock in stocks
    )

    # Calculate total investment
    total_investment = sum(
        stock.quantity * stock.entry_price
        for stock in stocks
    )

    # Calculate investment for each stock
    investment_by_stock = {}

    for stock in stocks:
        symbol = stock.symbol

        investment = stock.quantity * stock.entry_price

        investment_by_stock[symbol] = (
            investment_by_stock.get(symbol, 0) + investment
        )

    return {
        "total_holdings": total_holdings,
        "total_shares": round(total_shares, 2),
        "total_investment": round(total_investment, 2),
        "investment_by_stock": {
            symbol: round(amount, 2)
            for symbol, amount in investment_by_stock.items()
        }
    }

# GET ONE STOCK HOLDING
@router.get("/{stock_id}", response_model=PortfolioResponse)
def get_stock(stock_id: int, db: Session = Depends(get_db)):
    stock = db.query(Portfolio).filter(
        Portfolio.id == stock_id
    ).first()

    if stock is None:
        raise HTTPException(
            status_code=404,
            detail="Stock holding not found"
        )

    return stock


# DELETE A STOCK HOLDING
@router.delete("/{stock_id}")
def delete_stock(stock_id: int, db: Session = Depends(get_db)):
    stock = db.query(Portfolio).filter(
        Portfolio.id == stock_id
    ).first()

    if stock is None:
        raise HTTPException(
            status_code=404,
            detail="Stock holding not found"
        )

    db.delete(stock)
    db.commit()

    return {"message": "Stock holding deleted successfully"}
