from data.market_data import get_market_data
from indicators.technicals import add_indicators
from strategy.decision_engine import generate_decision
from trading.paper_trader import PaperTrader

df = get_market_data("AAPL", period="1y")
df = add_indicators(df)

trader = PaperTrader()

for i in range(50, len(df)):
    slice_df = df.iloc[:i]
    decision = generate_decision(slice_df, sentiment_score=0)
    price = float(slice_df["Close"].iloc[-1].values[0])
    trader.execute_trade(decision, price)

print("Final Portfolio Value:", trader.portfolio_value(price))