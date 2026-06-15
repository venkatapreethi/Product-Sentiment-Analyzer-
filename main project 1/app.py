from flask import Flask,render_template,request
from scraper import get_reviews
from sentiment import analyze_sentiment
from charts import create_charts
import webbrowser
import threading

app = Flask(__name__)

@app.route("/",methods=["GET","POST"])

def home():

    results=[]
    sentiments=[]

    if request.method=="POST":

        product=request.form["product"]

        reviews=get_reviews(product)

        for r in reviews:

            s=analyze_sentiment(r)

            results.append((r,s))
            sentiments.append(s)

        create_charts(reviews,sentiments)

    return render_template("index.html",results=results)

if __name__=="__main__":

    threading.Timer(1.5,lambda:webbrowser.open("http://127.0.0.1:5000")).start()

    app.run(debug=True)