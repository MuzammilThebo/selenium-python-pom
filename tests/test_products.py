"""
Test Suite: Products Page
"""

import pytest
import allure
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from test_data.users import SEARCH_TERMS


@allure.epic("E-Commerce App")
@allure.feature("Product Catalogue")
class TestProducts:

    @pytest.mark.smoke
    @pytest.mark.products
    @allure.story("Browse Products")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-004: Products page loads with at least one product")
    def test_products_page_loads(self, driver_with_screenshot):
        home = HomePage(driver_with_screenshot)
        products = ProductsPage(driver_with_screenshot)

        with allure.step("Navigate to Products page"):
            home.navigate_to_products()

        with allure.step("Assert All Products heading is visible"):
            assert products.is_products_page_loaded(), \
                "Products page heading not found"

        with allure.step("Assert at least one product card is displayed"):
            count = products.get_product_count()
            assert count > 0, f"Expected products on page, found {count}"
            allure.attach(
                f"Products visible: {count}",
                name="Product count",
                attachment_type=allure.attachment_type.TEXT
            )

    @pytest.mark.products
    @allure.story("Search Products")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-005: Search 'dress' returns relevant results")
    def test_search_returns_relevant_results(self, driver_with_screenshot):
        home = HomePage(driver_with_screenshot)
        products = ProductsPage(driver_with_screenshot)

        with allure.step("Navigate to Products page"):
            home.navigate_to_products()

        with allure.step(f"Search for keyword: '{SEARCH_TERMS['valid']}'"):
            products.search(SEARCH_TERMS["valid"])

        with allure.step("Assert results are returned"):
            titles = products.get_all_product_titles()
            assert len(titles) > 0, \
                f"Expected results for '{SEARCH_TERMS['valid']}', got none"

        with allure.step("Assert results contain the search keyword"):
            assert products.are_results_relevant(SEARCH_TERMS["valid"]), \
                f"Results don't contain '{SEARCH_TERMS['valid']}': {titles}"

            allure.attach(
                "\n".join(titles),
                name="Search results",
                attachment_type=allure.attachment_type.TEXT
            )

    @pytest.mark.products
    @allure.story("Search Products")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-006: Search — parametrized (valid and invalid keywords)")
    @pytest.mark.parametrize("keyword, expect_results", [
        ("dress", True),
        ("jeans", True),
        ("xyzabcnotaproduct99999", False),
    ])
    def test_search_parametrized(self, driver_with_screenshot, keyword, expect_results):
        """
        WHY parametrize:
        Instead of copy-pasting the same test 3 times, you give pytest a data table.
        Each row is a separate test run. pytest names them automatically:
          test_search_parametrized[dress-True]
          test_search_parametrized[jeans-True]
          test_search_parametrized[xyzabc...-False]
        Allure shows each parametrize run as a separate test node with its own steps.
        """
        home = HomePage(driver_with_screenshot)
        products = ProductsPage(driver_with_screenshot)

        with allure.step("Navigate to Products page"):
            home.navigate_to_products()

        with allure.step(f"Search for keyword: '{keyword}'"):
            products.search(keyword)

        with allure.step(f"Assert results present = {expect_results}"):
            titles = products.get_all_product_titles()
            has_results = len(titles) > 0
            assert has_results == expect_results, \
                f"keyword='{keyword}': expected_results={expect_results}, titles={titles}"
