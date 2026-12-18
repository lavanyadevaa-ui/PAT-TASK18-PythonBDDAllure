"""Settings loaded once from environment; credentials must not enter git."""
import os
from dotenv import load_dotenv
load_dotenv()
URL = os.getenv("ZEN_URL", "https://v2.zenclass.in/login")
USERNAME = os.getenv("ZEN_USERNAME", "")
PASSWORD = os.getenv("ZEN_PASSWORD", "")
INVALID_PASSWORD = os.getenv("ZEN_INVALID_PASSWORD", "definitely_wrong_password_123")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "20"))

def require_credentials():
    if not USERNAME or not PASSWORD:
        raise AssertionError("Set ZEN_USERNAME and ZEN_PASSWORD in .env before login tests")
