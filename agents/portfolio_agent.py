from models.holding import Holding
from services.analytics_service import AnalyticsService
from services.portfolio_service import PortfolioService
from tools.nse_tool import get_stock_price as get_nse_price
from tools.us_stock_tool import get_stock_price as get_us_price


class PortfolioAgent:

    def __init__(self):
        self.analytics_service = AnalyticsService()
        self.portfolio_service = PortfolioService()

    def portfolio_summary(self):

        summary = self.analytics_service.get_portfolio_summary()

        return f"""
Portfolio Summary

Total Holdings: {summary['total_holdings']}
Total Investment: ₹{summary['total_investment']}
Current Value: ₹{summary['current_value']}
Profit/Loss: ₹{summary['profit_loss']}
Return %: {summary['return_pct']}%
"""

    def show_holdings(self):

        holdings = self.portfolio_service.get_all_holdings()

        output = "Your Holdings\n\n"

        for holding in holdings:

            output += (
                f"{holding['symbol']} "
                f"({holding['exchange']}) - "
                f"{holding['quantity']} shares\n"
            )

        return output

    def get_price(self, symbol):

        try:
            price = get_nse_price(symbol)

            if price:
                return price

        except Exception:
            pass

        try:
            price = get_us_price(symbol)

            if price:
                return price

        except Exception:
            pass

        return "Symbol not found"

    def add_holding(self, symbol, quantity, buy_price):

        holding = Holding(
            symbol=symbol.upper(),
            exchange="NSE",
            quantity=quantity,
            asset_type="stock",
            buy_price=buy_price
        )

        self.portfolio_service.add_holding(holding)

        return f"{symbol.upper()} added successfully"

    def remove_holding(self, symbol):

        deleted = self.portfolio_service.delete_holding_by_symbol(
            symbol
        )

        if deleted:
            return f"{symbol.upper()} removed successfully"

        return "Holding not found"

    def update_holding(self, symbol, quantity):

        updated = self.portfolio_service.update_quantity(
            symbol,
            quantity
        )

        if updated:
            return f"{symbol.upper()} updated successfully"

        return "Holding not found"

    def chat(self, message):

        message = message.lower().strip()

        if "portfolio" in message:
            return self.portfolio_summary()

        elif "holdings" in message:
            return self.show_holdings()

        elif message.startswith("add"):

            words = message.split()

            if len(words) != 4:
                return "Use: add SYMBOL QUANTITY BUY_PRICE"

            return self.add_holding(
                words[1],
                float(words[2]),
                float(words[3])
            )

        elif message.startswith("remove"):

            words = message.split()

            if len(words) != 2:
                return "Use: remove SYMBOL"

            return self.remove_holding(
                words[1]
            )

        elif message.startswith("update"):

            words = message.split()

            if len(words) != 3:
                return "Use: update SYMBOL QUANTITY"

            return self.update_holding(
                words[1],
                float(words[2])
            )

        elif "price" in message:

            words = message.split()

            symbol = words[-1].upper()

            return self.get_price(symbol)

        return "Sorry, I don't understand."