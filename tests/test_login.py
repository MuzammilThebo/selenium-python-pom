"""
Test Suite: Authentication (Login / Logout)

ALLURE DECORATOR HIERARCHY (what interviewers expect you to know):
  @allure.epic     → top-level grouping (the product/module)
  @allure.feature  → a feature within the epic (like "Authentication")
  @allure.story    → a user story within the feature ("As a user, I want to log in")
  @allure.severity → how critical: BLOCKER > CRITICAL > NORMAL > MINOR > TRIVIAL
  @allure.title    → human-readable test name in the report (overrides the function name)

In the Allure UI these create a tree:
  E-Commerce App
  └── Authentication
      ├── [story] Login
      │   ├── TC-001 ...
      │   └── TC-002 ...
      └── [story] Logout
          └── TC-003 ...
"""

import pytest
import allure
from pages.home_page import HomePage
from pages.login_page import LoginPage
from test_data.users import VALID_USER, INVALID_USER


@allure.epic("E-Commerce App")
@allure.feature("Authentication")
class TestLogin:
    """
    Grouping tests in a class is optional in pytest but looks clean in Allure.
    The class name becomes a section header in the Suites view.
    """

    @pytest.mark.smoke
    @pytest.mark.auth
    @allure.story("Login")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC-001: Valid credentials — user sees their name in nav")
    def test_login_with_valid_credentials(self, driver_with_screenshot):
        home = HomePage(driver_with_screenshot)
        login = LoginPage(driver_with_screenshot)

        with allure.step("Navigate to Login page"):
            home.navigate_to_login()

        with allure.step(f"Login with valid credentials: {VALID_USER['email']}"):
            login.login(VALID_USER["email"], VALID_USER["password"])

        with allure.step("Assert user is shown as logged in"):
            assert home.is_user_logged_in(), \
                "Expected 'Logged in as <name>' to be visible after login"

        with allure.step(f"Assert nav shows username '{VALID_USER['name']}'"):
            assert VALID_USER["name"] in home.get_logged_in_username(), \
                f"Expected '{VALID_USER['name']}' in nav, got '{home.get_logged_in_username()}'"

    @pytest.mark.smoke
    @pytest.mark.auth
    @allure.story("Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-002: Invalid credentials — error message shown, not logged in")
    def test_login_with_invalid_credentials(self, driver_with_screenshot):
        home = HomePage(driver_with_screenshot)
        login = LoginPage(driver_with_screenshot)

        with allure.step("Navigate to Login page"):
            home.navigate_to_login()

        with allure.step("Submit invalid credentials"):
            login.login(INVALID_USER["email"], INVALID_USER["password"])

        with allure.step("Assert error message is visible"):
            assert login.is_login_error_visible(), \
                "Expected an error message for invalid credentials"

        with allure.step("Assert user is NOT logged in"):
            assert not home.is_user_logged_in(), \
                "User should NOT be logged in with wrong credentials"

    @pytest.mark.auth
    @allure.story("Logout")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-003: Logged-in user can logout and sees login link again")
    def test_logout(self, driver_with_screenshot):
        home = HomePage(driver_with_screenshot)
        login = LoginPage(driver_with_screenshot)

        with allure.step("Precondition: login successfully"):
            home.navigate_to_login()
            login.login(VALID_USER["email"], VALID_USER["password"])
            assert home.is_user_logged_in(), "Precondition failed: could not log in"

        with allure.step("Click Logout"):
            home.logout()

        with allure.step("Assert Signup/Login link is visible again"):
            assert home.is_visible(home.NAV_SIGNUP_LOGIN), \
                "Expected 'Signup / Login' link after logout"

        with allure.step("Assert username is no longer shown"):
            assert not home.is_user_logged_in(), \
                "Username should NOT appear after logout"
