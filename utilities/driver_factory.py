from selenium import webdriver
from config.config import BROWSER, HEADLESS, IMPLICIT_WAIT


def get_driver():
    """
    Factory function: returns a configured WebDriver instance.

    Selenium 4.6+ ships with selenium-manager built in — it automatically
    downloads the correct ChromeDriver/GeckoDriver for your installed browser.
    No third-party webdriver-manager needed; just call webdriver.Chrome() directly.

    Why a factory? One place to change browser config for all tests.
    """
    if BROWSER == "chrome":
        options = webdriver.ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        # Block Google ad domains — automationexercise.com has intrusive ads that can
        # cover the login form and cause TimeoutException on element interaction
        options.add_argument("--host-rules=MAP pagead2.googlesyndication.com 0.0.0.0")
        # Suppress "Chrome is being controlled by automated software" banner
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        driver = webdriver.Chrome(options=options)

    elif BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("--headless")

        driver = webdriver.Firefox(options=options)

    else:
        raise ValueError(f"Unsupported browser: '{BROWSER}'. Use 'chrome' or 'firefox'.")

    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.maximize_window()
    return driver
