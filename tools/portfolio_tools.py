from services.analytics_service import AnalyticsService
from agents.portfolio_agent import PortfolioAgent

analytics_service = AnalyticsService()
agent = PortfolioAgent()


def get_portfolio_summary():
    return analytics_service.get_portfolio_summary()


def get_live_price(symbol):
    return agent.get_price(symbol)