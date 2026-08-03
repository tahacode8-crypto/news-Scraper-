import os
from dotenv import load_dotenv

load_dotenv()

# ===============================
# API Keys
# ===============================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ===============================
# Cloudinary
# ===============================

CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
CLOUDINARY_UPLOAD_PRESET = os.getenv("CLOUDINARY_UPLOAD_PRESET")

# ===============================
# Facebook
# ===============================

FB_PAGE_ID = os.getenv("FB_PAGE_ID")
FB_PAGE_TOKEN = os.getenv("FB_PAGE_TOKEN")

# ===============================
# Gmail
# ===============================

GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO")

# ===============================
# Constants
# ===============================

MAX_ARTICLES = 2
REQUEST_TIMEOUT = 30
MIN_SCORE = 300
GEMINI_MODEL = "gemini-3.1-flash-lite"
HN_URL = "https://news.ycombinator.com/"