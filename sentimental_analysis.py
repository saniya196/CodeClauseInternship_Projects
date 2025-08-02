from textblob import TextBlob
def analyze_sentiment(text):
    blob=TextBlob(text)
    sentiment=blob.sentiment.polarity
    if sentiment>0:
        return "Positive sentiment"
    elif sentiment<0:
        return "Negative sentiment"
    else:
        return "Neutral sentiment"
    
if __name__ == "__main__":
    text = input("Enter text to analyze sentiment: ")
    result = analyze_sentiment(text)
    print(result)
