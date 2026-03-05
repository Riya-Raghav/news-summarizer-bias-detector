import requests
from bs4 import BeautifulSoup

def extract_article(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        article = ""
        for p in paragraphs:
            article += p.get_text() + " "

        return article

    except:
        return "Error extracting article."