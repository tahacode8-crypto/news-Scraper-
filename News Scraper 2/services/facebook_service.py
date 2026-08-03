import requests

from config import FB_PAGE_ID, FB_PAGE_TOKEN


def post_to_facebook(image_url, caption, blog_link):

    url = f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/photos"

    params = {
        "url": image_url,
        "caption": f"{caption}\n\nRead more: {blog_link}",
        "access_token": FB_PAGE_TOKEN,
    }

    response = requests.post(
        url,
        params=params,
        timeout=30,
    )

    # Raise an exception if Facebook returns an error
    response.raise_for_status()

    return response.json()