from typing import List
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):

    URL_PATH = "/products"

    # --- Search ---
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")

    # --- Product list ---
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".productinfo")
    PRODUCT_TITLES = (By.CSS_SELECTOR, ".productinfo p")
    ALL_PRODUCTS_HEADING = (By.CSS_SELECTOR, "h2.title.text-center")

    def is_products_page_loaded(self) -> bool:
        return self.is_visible(self.ALL_PRODUCTS_HEADING)

    def search(self, keyword: str):
        self.type(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def get_all_product_titles(self) -> List[str]:
        """Returns list of all visible product name strings."""
        elements = self.driver.find_elements(*self.PRODUCT_TITLES)
        return [el.text.strip() for el in elements]

    def are_results_relevant(self, keyword: str) -> bool:
        """Asserts at least one result title contains the search keyword (case-insensitive)."""
        titles = self.get_all_product_titles()
        return any(keyword.lower() in title.lower() for title in titles)

    def get_product_count(self) -> int:
        return len(self.driver.find_elements(*self.PRODUCT_CARDS))
