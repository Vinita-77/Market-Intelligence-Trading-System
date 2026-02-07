import yfinance as yf

def get_market_data(symbol, period="6mo"):
    df = yf.download(symbol, period=period)
    df.dropna(inplace=True)
    return df