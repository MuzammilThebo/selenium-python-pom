import os
import allure
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from config.config import EXPLICIT_WAIT
from utilities.logger import get_logger


class BasePage:
    """
    The base class every page object inherits from.

    WHY: In scraping you repeat driver.find_element() everywhere.
    In a framework, you centralise all Selenium interactions here.
    Every page object gets these methods for free via inheritance.

    @allure.step decorators turn each method into a named step in the Allure report.
    When a test runs, Allure shows: "Click NAV_LOGIN → Type email → Type password → Click LOGIN_BUTTON"
    This is the test body without needing to read code — visible to non-technical stakeholders.
    """

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.log = get_logger(self.__class__.__name__)

    # ------------------------------------------------------------------ #
    #  Core interaction methods                                            #
    # ------------------------------------------------------------------ #

    @allure.step("Find element: {locator}")
    def find(self, locator: tuple) -> WebElement:
        """Wait until element is present in DOM, then return it."""
        self.log.debug(f"Finding element: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator: tuple) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Click element: {locator}")
    def click(self, locator: tuple):
        self.log.debug(f"Clicking: {locator}")
        self.find_clickable(locator).click()

    @allure.step("Type '{text}' into {locator}")
    def type(self, locator: tuple, text: str):
        """Clear field first, then type. Avoids appending to existing values."""
        self.log.debug(f"Typing '{text}' into {locator}")
        element = self.find_clickable(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Get text from {locator}")
    def get_text(self, locator: tuple) -> str:
        return self.find(locator).text.strip()

    def is_visible(self, locator: tuple) -> bool:
        """Non-throwing visibility check — returns True/False. No @allure.step (too noisy)."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def wait_for_url_contains(self, partial_url: str):
        self.wait.until(EC.url_contains(partial_url))

    # ------------------------------------------------------------------ #
    #  Navigation                                                          #
    # ------------------------------------------------------------------ #

    @allure.step("Open URL: {url}")
    def open(self, url: str):
        self.log.info(f"Navigating to: {url}")
        self.driver.get(url)

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    # ------------------------------------------------------------------ #
    #  Ad / Popup handling                                                 #
    # ------------------------------------------------------------------ #

    def dismiss_ad_if_present(self):
        """
        automationexercise.com shows Google ads that can overlay form elements.
        This checks for common ad close buttons and dismisses them silently.
        Called from conftest after every page navigation.
        """
        from selenium.webdriver.common.by import By
        import time
        time.sleep(1)  # brief pause for ad iframe to render
        try:
            # Ad close button (×) that appears on the site
            close_btn = self.driver.find_element(By.CSS_SELECTOR, "button[id*='dismiss'], .adsbygoogle + div button, #dismiss-button")
            if close_btn.is_displayed():
                close_btn.click()
                self.log.debug("Dismissed ad overlay via close button")
        except Exception:
            pass

        # Switch out of any lingering iframes back to main content
        try:
            self.driver.switch_to.default_content()
        except Exception:
            pass

    # ------------------------------------------------------------------ #
    #  Screenshot — embeds into Allure report AND saves to disk            #
    # ------------------------------------------------------------------ #

    def attach_screenshot_to_allure(self, name: str = "screenshot"):
        """
        Captures a screenshot and attaches it DIRECTLY inside the Allure report.
        This is different from just saving to disk:
          - pytest-html approach: save file → link in HTML table
          - Allure approach: embed PNG bytes inline → viewable inside the test node
        """
        png_bytes = self.driver.get_screenshot_as_png()
        allure.attach(
            png_bytes,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
        self.log.info(f"Screenshot attached to Allure report: {name}")

    def take_screenshot(self, name: str = "screenshot") -> str:
        """Saves a screenshot to disk and returns the path."""
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join("screenshots", f"{name}_{timestamp}.png")
        self.driver.save_screenshot(path)
        self.log.info(f"Screenshot saved: {path}")
        return path
