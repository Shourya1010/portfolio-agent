from services.portfolio_service import PortfolioService
from models.holding import Holding

service = PortfolioService()

# CREATE
holding = Holding(
    symbol="TCS",
    quantity=10,
    asset_type="stock",
    buy_price=3500,
    current_price=4200
)
holding_id = service.add_holding(holding)
print("Created:", holding_id)

# READ ONE
record = service.get_holding_by_id(holding_id)
print("Fetched:", record)

# UPDATE
updated = service.update_holding(
    holding_id,
    {"quantity": 20}
)
print("Updated:", updated)

# VERIFY UPDATE
record = service.get_holding_by_id(holding_id)
print("After Update:", record)

# DELETE
deleted = service.delete_holding(holding_id)
print("Deleted:", deleted)

# VERIFY DELETE
record = service.get_holding_by_id(holding_id)
print("After Delete:", record)