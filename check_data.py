from services.portfolio_service import PortfolioService

service = PortfolioService()

holdings = service.get_all_holdings()

for h in holdings:
    print(h)