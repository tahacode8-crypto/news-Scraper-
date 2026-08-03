from dataclasses import dataclass

@dataclass
class Article:

    title: str
    url: str
    score: int = 0

    content: str = ""

    hook: str = ""

    facebook_post: str = ""

    image_prompt: str = ""

    image_url: str = ""

    cloudinary_url: str = ""