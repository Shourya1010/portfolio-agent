from models.holding import Holding
from services.portfolio_service import PortfolioService
from database import holdings_collection

service = PortfolioService()

holding = Holding(
    symbol="TCS",
    exchange="NSE",
    quantity=10,
    asset_type="stock",
    buy_price=3500
)

inserted_id = service.add_holding(holding)

print("Inserted ID:", inserted_id)
print("Count:", holdings_collection.count_documents({}))
print("Documents:", list(holdings_collection.find()))