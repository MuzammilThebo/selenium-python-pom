import os
from dotenv import load_dotenv

load_dotenv()

# Valid account — created manually on automationexercise.com
# Loaded from .env so credentials are never hardcoded
VALID_USER = {
    "email": os.getenv("TEST_EMAIL", ""),
    "password": os.getenv("TEST_PASSWORD", ""),
    "name": os.getenv("TEST_USERNAME", "Test User"),
}

# Invalid credentials for negative test cases
INVALID_USER = {
    "email": "notareal@email.xyz",
    "password": "wrongpassword123",
}

# Search terms for product search tests
SEARCH_TERMS = {
    "valid": "dress",
    "no_results": "xyzabcnotaproduct99999",
}
