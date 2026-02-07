def generate_decision(df, sentiment_score, demo=False):
    latest_rsi = df["RSI"].iloc[-1]
    latest_macd = df["MACD"].iloc[-1]

    if demo:
        if latest_macd > 0:
            return "BUY"
        else:
            return "SELL"

    if latest_rsi < 30 and sentiment_score > 0:
        return "BUY"
    elif latest_rsi > 70 and sentiment_score < 0:
        return "SELL"
    else:
        return "HOLD"