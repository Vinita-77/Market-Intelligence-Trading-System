# 📊 Autonomous Market Intelligence & Trading Decision System

## Problem Statement
Retail traders lack tools that combine market data and news sentiment.

## Solution
A Python-based system that analyzes price trends and news sentiment to make intelligent trading decisions.

## Future Scope
- Live broker integration
- ML-based prediction
- Multi-asset trading

## 🚀 Features
- Real-time stock data using Yahoo Finance
- RSI and MACD technical indicators
- News sentiment analysis using VADER
- Buy / Sell / Hold decision engine
- Interactive Streamlit dashboard
- Modular & scalable architecture

## 🧠 Tech Stack
- Python
- Streamlit
- Pandas, NumPy
- yFinance
- VADER Sentiment Analysis
- Technical Analysis (TA)

## 🏗 Project Architecture
- `dashboard/` → Streamlit UI
- `sentiment/` → News sentiment analysis
- `strategy/` → Trading decision logic
- `trading/` → Paper trading simulation

## ▶️ How to Run Locally
```bash
pip install -r requirements.txt
streamlit run dashboard/app.py