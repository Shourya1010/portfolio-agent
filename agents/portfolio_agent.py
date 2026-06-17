from email.mime import message

from services.analytics_service import AnalyticsService
from tools.nse_tool import get_stock_price as get_nse_price
from tools.us_stock_tool import get_stock_price as get_us_price
from services.portfolio_service import PortfolioService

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

    def get_price(self, symbol):



        holdings = self.portfolio_service.get_all_holdings()

        for holding in holdings:


            if holding["symbol"].upper() == symbol.upper():


                exchange = holding["exchange"]


                if exchange == "NSE":

                    return get_nse_price(symbol)
                

                elif exchange == "US":

                    return get_us_price(symbol)
                

                return "Symbol not found in portfolio"


    def chat(self, message):

        message = message.lower() 


        if "portfolio" in message:

            return self.portfolio_summary()

        elif "holdings" in message:
            return self.portfolio_service.get_all_holdings()

        elif "price" in message:


            words = message.split()
        
            symbol = words[-1].upper()

            return self.get_price(symbol)
        

        return "Sorry, I don't understand."