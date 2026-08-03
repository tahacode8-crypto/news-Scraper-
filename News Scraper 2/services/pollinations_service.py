import requests
from urllib.parse import quote


def generate_background_image(image_prompt: str) -> bytes:
    """
    Generate an AI image using Pollinations and return the image bytes.
    """

    encoded_prompt = quote(image_prompt)

    url = (
        f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        "?width=1536"
        "&height=1024"
        "&nologo=true"
    )

    response = requests.get(
        url,
        timeout=60,
    )

    response.raise_for_status()

    return response.content