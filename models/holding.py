from pydantic import BaseModel

class Holding(BaseModel):
    symbol: str
    exchange: str
    quantity: float
    asset_type: str
    buy_price: float