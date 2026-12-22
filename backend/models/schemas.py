
from pydantic import BaseModel, Field, ConfigDict


class PortfolioCreate(BaseModel):
    symbol: str = Field(min_length=1, max_length=20)
    quantity: float = Field(gt=0)
    entry_price: float = Field(gt=0)


class PortfolioResponse(BaseModel):
    id: int
    symbol: str
    quantity: float
    entry_price: float

    model_config = ConfigDict(from_attributes=True)
