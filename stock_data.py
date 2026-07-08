"""
stock_data.py
-------------------------
Contains sample stock prices.
"""

STOCKS = {
    "AAPL": 210.50,
    "GOOGL": 178.25,
    "MSFT": 495.30,
    "TSLA": 315.75,
    "AMZN": 225.40,
    "META": 720.15,
    "NVDA": 182.80,
    "NFLX": 1345.60
}


def get_stock_price(symbol):
    """
    Returns the current price of a stock.
    """

    symbol = symbol.upper()

    return STOCKS.get(symbol)
