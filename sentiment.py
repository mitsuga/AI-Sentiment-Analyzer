from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

print("=== AI Sentiment Analyzer ===")

text = input("Enter a sentence: ").strip()

print("\nYou entered:", repr(text))

score = analyzer.polarity_scores(text)

print("\nSentiment Scores:")
print(score)

compound = score["compound"]

if compound >= 0.05:
    print("Sentiment: Positive 😊")
elif compound <= -0.05:
    print("Sentiment: Negative 😞")
else:
    print("Sentiment: Neutral 😐")