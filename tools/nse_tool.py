import yfinance as yf   # type: ignore

def get_stock_price(symbol):# type: ignore
    stock = yf.Ticker(symbol + ".NS")# type: ignore

    data = stock.history(period="1d") # type: ignore

    return float(data["Close"].iloc[-1])