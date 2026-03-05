# AI News Summarizer & Bias Detector

An AI-powered web application that summarizes long news articles and analyzes political bias within the content.
The system classifies bias into **Left-Leaning, Right-Leaning, or Neutral** and provides a visual percentage-based bias analysis.

---

## 🚀 Features

* **News Article Summarization**
  Automatically generates a concise summary of lengthy news articles.

* **Political Bias Detection**
  Detects ideological bias in the article content.

* **Bias Percentage Visualization**
  Displays Left, Right, and Neutral bias levels with progress bars.

* **Article URL Scraping**
  Extracts article content directly from a provided news link.

* **User-Friendly Web Interface**
  Simple interface to paste an article or URL and analyze instantly.

---

## 🧠 How It Works

1. The user pastes a **news article or URL**.
2. The application extracts and cleans the text.
3. A **frequency-based summarization algorithm** generates a summary.
4. A **keyword-based bias detection system** analyzes ideological leaning.
5. Results are displayed with **bias percentages and visual progress bars**.

---

## 🛠 Tech Stack

* **Python**
* **Flask**
* **BeautifulSoup**
* **HTML**
* **CSS**
* **JavaScript (basic UI behavior)**

---

## 📂 Project Structure

```
news-summarizer-bias-detector
│
├── app.py
├── summarizer.py
├── bias_detector.py
├── scraper.py
├── requirements.txt
│
└── templates
    └── index.html
```

---

## ⚙️ Installation & Setup

1. Clone the repository

```
git clone https://github.com/Riya-Raghav/news-summarizer-bias-detector.git
```

2. Navigate to the project folder

```
cd news-summarizer-bias-detector
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Run the application

```
python app.py
```

5. Open in browser

```
http://127.0.0.1:5000
```

---

## 📊 Example Output

The application returns:

* Article summary
* Detected bias type
* Bias percentages:

  * Left Bias
  * Neutral
  * Right Bias

---

## 🎯 Future Improvements

* Use **Transformer-based NLP models** for more accurate summarization.
* Train a **machine learning classifier** for bias detection.
* Add **sentiment analysis**.
* Deploy the project online.

---

## 👩‍💻 Author

**Riya Raghav**
B.Tech Computer Science (AI/ML)
