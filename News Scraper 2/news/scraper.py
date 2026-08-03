import requests

from markdownify import markdownify


def fetch_article_markdown(url):

    response = requests.get(
        url,
        timeout=20,
        headers={
            "User-Agent": "Mozilla/5.0"
        },
    )

    response.raise_for_status()

    markdown = markdownify(response.text)

    return markdown[:6000]