import json
import re
import requests
from pathlib import Path

from config import GEMINI_API_KEY, GEMINI_MODEL



# Load Prompt


def load_prompt(filename: str) -> str:
    """Load a prompt from the prompts folder."""

    return Path(
        "prompts",
        filename
    ).read_text(
        encoding="utf-8"
    )


# Gemini API Call

def call_gemini(prompt: str) -> str:
    """Send a prompt to Gemini and return the response text."""

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent"
    )

    headers = {
        "x-goog-api-key": GEMINI_API_KEY,
        "Content-Type": "application/json",
    }

    body = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=body,
        timeout=30,
    )

    response.raise_for_status()

    data = response.json()

    return data["candidates"][0]["content"]["parts"][0]["text"]


# Clean Gemini JSON

def clean_json(text: str) -> dict:
    """Remove markdown fences and convert Gemini JSON into a dictionary."""

    cleaned = re.sub(
        r"```json|```",
        "",
        text
    ).strip()

    return json.loads(cleaned)


# Facebook Content

def generate_fb_content(title: str, article_md: str):

    prompt = load_prompt(
        "facebook_prompt.md"
    )

    prompt = prompt.format(
        title=title,
        article=article_md
    )

    response = call_gemini(prompt)

    print("\n===== GEMINI RAW RESPONSE =====")
    print(response)
    print("==============================\n")

    return clean_json(response)


# Email HTML

def generate_email_html(
    title: str,
    url: str,
    article_md: str,
):

    prompt = load_prompt(
        "email_prompt.md"
    )

    prompt = prompt.format(
        title=title,
        url=url,
        article_md=article_md,
    )

    response = call_gemini(prompt)

    return response.strip()