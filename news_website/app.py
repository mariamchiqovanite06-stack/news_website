from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "news_data.json"

def load_news():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_news(news_list):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(news_list, f, indent=2, ensure_ascii=False)


@app.route("/")
def index():
    news = load_news()
    recent_news = sorted(news, key=lambda x: x.get("date", ""), reverse=True)[:3]
    return render_template("index.html", recent_news=recent_news)


@app.route("/news")
def news_page():
    news = load_news()
    news_sorted = sorted(news, key=lambda x: x.get("date", ""), reverse=True)
    return render_template("news.html", news=news_sorted)


@app.route("/add-news", methods=["GET", "POST"])
def add_news():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        summary = request.form.get("summary", "").strip()
        content = request.form.get("content", "").strip()

        if title and summary:
            news = load_news()
            new_article = {
                "title": title,
                "summary": summary,
                "content": content or summary,  # fallback
                "date": datetime.now().strftime("%Y-%m-%d")
            }
            news.append(new_article)
            save_news(news)
            return redirect(url_for("news_page"))

    return render_template("add_news.html")

if __name__ == "__main__":
    app.run(debug=True)