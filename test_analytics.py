from services.analytics_service import AnalyticsService

analytics = AnalyticsService()

summary = analytics.get_portfolio_summary()

print(summary)