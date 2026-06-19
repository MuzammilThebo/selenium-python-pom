from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import BASE_URL


class HomePage(BasePage):
    """
    Represents automationexercise.com's home page.

    LOCATOR CONVENTION:
    Define all locators as class-level tuples at the top.
    WHY: If the site changes a selector, you fix it in ONE place.
    In scraping you usually scatter By.XPATH everywhere — here they're named.
    """

    # --- Locators ---
    NAV_SIGNUP_LOGIN = (By.CSS_SELECTOR, "a[href='/login']")
    NAV_LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    NAV_PRODUCTS = (By.CSS_SELECTOR, "a[href='/products']")
    NAV_CART = (By.CSS_SELECTOR, "a[href='/view_cart']")

    LOGGED_IN_USERNAME = (By.CSS_SELECTOR, "li b")
    HOME_CAROUSEL = (By.ID, "slider")

    def open_home(self):
        self.open(BASE_URL)

    def navigate_to_login(self):
        self.click(self.NAV_SIGNUP_LOGIN)

    def navigate_to_products(self):
        self.click(self.NAV_PRODUCTS)

    def navigate_to_cart(self):
        self.click(self.NAV_CART)

    def is_home_page_loaded(self) -> bool:
        return self.is_visible(self.HOME_CAROUSEL)

    def is_user_logged_in(self) -> bool:
        """After login, the nav shows 'Logged in as <username>'."""
        return self.is_visible(self.LOGGED_IN_USERNAME)

    def get_logged_in_username(self) -> str:
        return self.get_text(self.LOGGED_IN_USERNAME)

    def logout(self):
        self.click(self.NAV_LOGOUT)
