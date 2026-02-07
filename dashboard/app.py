import streamlit as st
import sys
import os
sys.path.append(os.getcwd())
from data.market_data import get_market_data
from indicators.technicals import add_indicators
from strategy.decision_engine import generate_decision
from trading.paper_trader import PaperTrader
from sentiment.sentiment_analyzer import get_news_headlines, analyze_sentiment
from strategy.decision_engine import generate_decision
from trading.paper_trader import PaperTrader

st.set_page_config(page_title="Autonomous Market Intelligence System")

st.title("📈 Autonomous Market Intelligence System")

# -----------------------------
# 1. STOCK SELECTION
# -----------------------------
symbol = st.selectbox(
    "Select Stock",
    ["AAPL", "MSFT", "GOOGL", "TSLA", "INFY"]
)

# -----------------------------
# 2. MARKET DATA
# -----------------------------
df = get_market_data(symbol)
df = add_indicators(df)

st.subheader("Market Price")
st.line_chart(df["Close"])

# -----------------------------
# 3. SENTIMENT + DECISION
# -----------------------------
news = get_news_headlines(symbol)
sentiment_score = analyze_sentiment(news)

decision = generate_decision(df, sentiment_score)

# -----------------------------
# 4. TRADING ENGINE
# -----------------------------
trader = PaperTrader()
price = float(df["Close"].iloc[-1])

trader.execute_trade(decision, price)

# -----------------------------
# 5. DASHBOARD OUTPUTS
# -----------------------------
# BUY / SELL / HOLD Badge
if decision == "BUY":
    st.success("📈 BUY Signal")
elif decision == "SELL":
    st.error("📉 SELL Signal")
else:
    st.warning("⏸ HOLD Signal")

# Portfolio Value
st.metric(
    "Portfolio Value",
    f"₹ {round(trader.portfolio_value(price), 2)}"
)

# -----------------------------
# 6. INDICATORS
# -----------------------------
st.subheader("RSI Indicator")
st.line_chart(df["RSI"])

st.subheader("MACD Indicator")
st.line_chart(df["MACD"])
