"""
conftest.py — pytest's special config/fixture file.

WHY THIS EXISTS:
In scraping you'd do driver = webdriver.Chrome() at the top of your script.
In pytest, you use fixtures. A fixture is a function that:
  1. Sets something up (browser open)
  2. Yields control to the test
  3. Tears down after the test (browser close) — even if the test fails

Fixtures declared here are automatically available to ALL tests in this folder
without needing to import them. That's pytest magic.

SCOPE:
  - scope="function" (default): new browser per test — full isolation
  - scope="session": one browser for all tests — faster but tests share state

For a portfolio, function scope is correct. In real teams you'd discuss trade-offs.
"""

import pytest
import allure
import os
from utilities.driver_factory import get_driver
from pages.base_page import BasePage
from config.config import BASE_URL


@pytest.fixture(scope="function")
def driver():
    """
    Provides a fresh WebDriver for each test.
    The `yield` splits setup (before) from teardown (after).
    Everything after yield runs even if the test raises an exception.
    """
    browser = get_driver()
    browser.get(BASE_URL)
    BasePage(browser).dismiss_ad_if_present()
    yield browser
    browser.quit()


@pytest.fixture(scope="function")
def driver_with_screenshot(request):
    """
    Provides a WebDriver that:
      - On PASS: closes cleanly
      - On FAIL: attaches a screenshot DIRECTLY into the Allure report node,
        then also saves it to screenshots/ for the pytest-html report

    WHY two destinations:
      - Allure: the PNG is embedded in the step timeline — click the failed step, see the screen
      - screenshots/: the pytest-html report links to these files
    """
    browser = get_driver()
    browser.get(BASE_URL)
    BasePage(browser).dismiss_ad_if_present()
    yield browser

    if request.node.rep_call.failed:
        test_name = request.node.name

        # 1. Embed into Allure report (most important for portfolio demos)
        allure.attach(
            browser.get_screenshot_as_png(),
            name=f"FAILED: {test_name}",
            attachment_type=allure.attachment_type.PNG
        )

        # 2. Also save to disk for pytest-html
        os.makedirs("screenshots", exist_ok=True)
        path = f"screenshots/{test_name}.png"
        browser.save_screenshot(path)

    browser.quit()


# This hook enables the rep_call attribute used above
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
