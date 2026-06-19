import os
from dotenv import load_dotenv

load_dotenv()

# --- Site ---
BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")

# --- Browser ---
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

# --- Waits ---
# Implicit wait: how long Selenium waits when finding ANY element before raising NoSuchElementException
# Keep this low — rely on explicit waits in page objects instead
IMPLICIT_WAIT = 5

# Explicit wait timeout: max seconds WebDriverWait will poll before raising TimeoutException
EXPLICIT_WAIT = 15

# --- Credentials (loaded from .env, never hardcoded) ---
TEST_EMAIL = os.getenv("TEST_EMAIL", "")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
