import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
if not BASE_URL:
    raise ValueError("BASE_URL must be set in .env")

HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

DEFAULT_EMAIL = os.getenv("DEFAULT_EMAIL")
DEFAULT_PASSWORD = os.getenv("DEFAULT_PASSWORD")
if not DEFAULT_EMAIL or not DEFAULT_PASSWORD:
    raise ValueError("DEFAULT_EMAIL and DEFAULT_PASSWORD must be set in .env")
