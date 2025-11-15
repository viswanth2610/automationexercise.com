import pytest

from Pages.CartPage import CartPage
from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage

@pytest.mark.usefixtures("setup")

class TestAddProducts:

    def test_add_products(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        products_page = ProductsPage(self.driver)
        products_page.add_to_cart("Blue Top")
        products_page.continue_shopping()
        products_page.add_to_cart("Men Tshirt")
        products_page.go_to_cart()
        cart_page = CartPage(self.driver)
        total_products_in_cart, product_names = cart_page.total_products_in_cart()

        expected_products = ["Blue Top", "Men Tshirt"]
        assert total_products_in_cart == len(
            expected_products), f"❌ Expected {len(expected_products)} items, but got {total_products_in_cart}"
        assert all(
            prod in product_names for prod in expected_products), f"❌ Some expected products are missing in the cart"
        cart_page.get_product_details("Men Tshirt")
        cart_page.get_product_details("Blue Top")
