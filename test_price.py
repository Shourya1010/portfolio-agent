from services.price_service import PriceService

service = PriceService()

print(service.get_stock_price("TCS", "NSE"))
print(service.get_stock_price("RELIANCE", "NSE"))