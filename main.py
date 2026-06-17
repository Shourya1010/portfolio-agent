from services.portfolio_service import PortfolioService

service = PortfolioService()

service.add_holding({
    "symbol": "TCS",
    "quantity": 10,
    "asset_type": "INDIAN_STOCK"
})

print(service.get_all_holdings())