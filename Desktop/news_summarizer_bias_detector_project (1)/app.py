from flask import Flask, render_template, request
from summarizer import summarize_text
from bias_detector import detect_bias
from scraper import extract_article

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    summary = None
    bias = None
    article = ""

    if request.method == "POST":

        url = request.form.get("url")
        article = request.form.get("article")
        if url and url.strip():
            article = extract_article(url)

        if article:
            summary = summarize_text(article)
            bias = detect_bias(article)

    return render_template(
        "index.html",
        summary=summary,
        bias=bias,
        article=article
    )

if __name__ == "__main__":
    app.run(debug=True)