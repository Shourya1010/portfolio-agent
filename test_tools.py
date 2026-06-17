from tools.portfolio_tools import (
    get_portfolio_summary,
    get_live_price
)

print("PORTFOLIO SUMMARY")
print(get_portfolio_summary())

print("\nTCS PRICE")
print(get_live_price("TCS"))

print("\nAAPL PRICE")
print(get_live_price("AAPL"))