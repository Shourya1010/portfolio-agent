from services.portfolio_service import PortfolioService
from services.price_service import PriceService


class AnalyticsService:

    def __init__(self):
        self.portfolio_service = PortfolioService()
        self.price_service = PriceService()

    def get_portfolio_summary(self):

        holdings = self.portfolio_service.get_all_holdings()

        print("\n===== HOLDINGS FROM DB =====")
        print(holdings)

        total_investment = 0
        current_value = 0

        for holding in holdings:

            print("\nProcessing Holding:")
            print(holding)

            quantity = holding.get("quantity", 0)
            buy_price = holding.get("buy_price", 0)

            investment = quantity * buy_price

            symbol = holding.get("symbol")
            exchange = holding.get("exchange", "NSE")

            current_price = self.price_service.get_stock_price(
                symbol,
                exchange
            )

            print(f"Symbol: {symbol}")
            print(f"Exchange: {exchange}")
            print(f"Buy Price: {buy_price}")
            print(f"Current Price: {current_price}")

            if current_price is None:
                print("Price fetch failed. Skipping...")
                continue

            value = quantity * current_price

            total_investment += investment
            current_value += value

        profit_loss = current_value - total_investment

        return_pct = 0

        if total_investment > 0:
            return_pct = (profit_loss / total_investment) * 100

        return {
            "total_holdings": len(holdings),
            "total_investment": round(total_investment, 2),
            "current_value": round(current_value, 2),
            "profit_loss": round(profit_loss, 2),
            "return_pct": round(return_pct, 2)
        }