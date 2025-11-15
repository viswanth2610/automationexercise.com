import pytest

from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage

@pytest.mark.usefixtures("setup")

class TestSearchForProduct:

    def test_search_for_product(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        product_page = ProductsPage(self.driver)
        product_page.products()
        product_page.search_product("Men Tshirt")
        product_page.search_product("M")