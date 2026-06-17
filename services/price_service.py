import yfinance as yf


class PriceService:

    def get_stock_price(self, symbol: str, exchange: str):

        try:

            if exchange == "NSE":
                yahoo_symbol = f"{symbol}.NS"

            elif exchange == "US":
                yahoo_symbol = symbol

            else:
                yahoo_symbol = symbol

            stock = yf.Ticker(yahoo_symbol)

            data = stock.history(period="1d")

            if data.empty:
                return None

            return float(data["Close"].iloc[-1])

        except Exception as e:
            print(f"Price Error: {e}")
            return None