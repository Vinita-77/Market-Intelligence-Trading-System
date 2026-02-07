from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def get_news_headlines(symbol):
    return [
        f"{symbol} stock shows strong growth potential",
        f"Market sentiment around {symbol} is positive",
        f"Analysts discuss risks and rewards of {symbol}"
    ]

def analyze_sentiment(headlines):
    scores = []

    for text in headlines:
        score = analyzer.polarity_scores(text)["compound"]
        scores.append(score)

    return sum(scores) / len(scores)