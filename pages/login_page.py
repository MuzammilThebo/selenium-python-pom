from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Covers both Login and New User Signup sections — they live on the same /login URL.
    """

    URL_PATH = "/login"

    # --- Login section ---
    LOGIN_EMAIL = (By.CSS_SELECTOR, "input[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "input[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[data-qa='login-button']")
    LOGIN_ERROR = (By.CSS_SELECTOR, "p[style='color: red;']")

    # --- Signup section ---
    SIGNUP_NAME = (By.CSS_SELECTOR, "input[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "button[data-qa='signup-button']")
    SIGNUP_EMAIL_ERROR = (By.CSS_SELECTOR, "p[style='color: red;']")

    def login(self, email: str, password: str):
        """Fills and submits the login form."""
        self.type(self.LOGIN_EMAIL, email)
        self.type(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_login_error(self) -> str:
        return self.get_text(self.LOGIN_ERROR)

    def is_login_error_visible(self) -> bool:
        return self.is_visible(self.LOGIN_ERROR)

    def start_signup(self, name: str, email: str):
        """Fills and submits the new-user signup initiation form."""
        self.type(self.SIGNUP_NAME, name)
        self.type(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BUTTON)
