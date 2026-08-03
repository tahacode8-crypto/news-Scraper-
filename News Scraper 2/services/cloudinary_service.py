import requests
from urllib.parse import quote

from config import (
    CLOUDINARY_CLOUD_NAME,
    CLOUDINARY_UPLOAD_PRESET,
)


def upload_to_cloudinary(image_bytes: bytes) -> dict:
    """
    Upload an image to Cloudinary.

    Returns the full Cloudinary response.
    """

    url = (
        f"https://api.cloudinary.com/v1_1/"
        f"{CLOUDINARY_CLOUD_NAME}/image/upload"
    )

    files = {
        "file": (
            "image.png",
            image_bytes,
            "image/png",
        )
    }

    data = {
        "upload_preset": CLOUDINARY_UPLOAD_PRESET
    }

    response = requests.post(
        url,
        files=files,
        data=data,
        timeout=60,
    )

    response.raise_for_status()

    return response.json()


def build_overlay_url(
    public_id: str,
    hook_text: str,
) -> str:
    """
    Build a Cloudinary URL with the hook text
    rendered on top of the generated image.
    """

    hook_encoded = quote(
        hook_text.upper()
    )

    return (
        f"https://res.cloudinary.com/{CLOUDINARY_CLOUD_NAME}/image/upload/"
        f"w_1536,h_1024,c_fill/"
        f"co_yellow,l_text:Impact_90_bold:{hook_encoded},"
        f"g_north,y_80,w_1300,c_fit/"
        f"co_black,e_outline:20/"
        f"{public_id}.png"
    )