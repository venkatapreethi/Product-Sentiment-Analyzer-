import matplotlib.pyplot as plt
from wordcloud import WordCloud

def create_charts(reviews, sentiments):

    if len(sentiments) == 0:
        print("No reviews found. Charts not created.")
        return

    pos = sentiments.count("Positive")
    neg = sentiments.count("Negative")
    neu = sentiments.count("Neutral")

    labels = ["Positive", "Negative", "Neutral"]
    values = [pos, neg, neu]

    # If all values are zero, avoid pie chart crash
    if sum(values) == 0:
        print("No sentiment values.")
        return

    # PIE CHART
    plt.figure()
    plt.pie(values, labels=labels, autopct='%1.1f%%')
    plt.title("Sentiment Distribution")
    plt.savefig("static/pie.png")
    plt.close()

    # BAR GRAPH
    plt.figure()
    plt.bar(labels, values)
    plt.title("Sentiment Count")
    plt.savefig("static/bar.png")
    plt.close()

    # WORD CLOUD
    text = " ".join(reviews)

    wc = WordCloud(width=800, height=400, background_color="white").generate(text)

    plt.figure()
    plt.imshow(wc)
    plt.axis("off")
    plt.savefig("static/wordcloud.png")
    plt.close()