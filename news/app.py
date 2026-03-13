from flask import Flask, render_template
from news_api import get_news

app = Flask(__name__)

@app.route("/")
def home():

    articles = get_news()

    return render_template("index.html", articles=articles)


if __name__ == "__main__":
    app.run(debug=True)