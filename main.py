from data.market_data import get_market_data
from data.news_data import get_news_headlines
from indicators.technicals import add_indicators
from sentiment.sentiment_analyzer import analyze_sentiment
from strategy.decision_engine import generate_decision
from trading.paper_trader import PaperTrader

df = get_market_data("AAPL")
df = add_indicators(df)
print(df.columns)

news = get_news_headlines()
sentiment_score = analyze_sentiment(news)

decision = generate_decision(df, sentiment_score, demo=True)

trader = PaperTrader()
price = float(df["Close"].iloc[-1].values[0])
trader.execute_trade(decision, price)

print("Decision:", decision)
print("Portfolio Value:", round(trader.portfolio_value(price), 2))