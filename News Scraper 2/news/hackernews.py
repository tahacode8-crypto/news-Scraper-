import re
import requests
from bs4 import BeautifulSoup

from config import MIN_SCORE


def fetch_hn_articles():
    """Fetch articles from Hacker News."""

    response = requests.get(
        "https://news.ycombinator.com/",
        timeout=15,
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    articles = []

    for row in soup.select("tr.athing"):

        title_element = row.select_one("span.titleline > a")

        if not title_element:
            continue

        title = title_element.get_text(strip=True)

        url = title_element.get("href")

        subtext = row.find_next_sibling("tr")

        score_element = (
            subtext.select_one("span.score")
            if subtext
            else None
        )

        score = (
            int(re.sub(r"\D", "", score_element.get_text()))
            if score_element
            else 0
        )

        articles.append(
            {
                "title": title,
                "url": url,
                "score": score,
            }
        )

    return articles


def filter_articles(articles):

    return [
        article
        for article in articles
        if article["score"] >= MIN_SCORE
    ]