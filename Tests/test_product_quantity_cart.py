import time

import pytest

from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage
from Pages.CartPage import CartPage

@pytest.mark.usefixtures("setup")

class TestProductQuantityCartPage:

    def test_product_quantity_cart(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        product_page = ProductsPage(self.driver)
        product_page.products()
        product_page.view_product("Men Tshirt")
        product_page.enter_quantity(4)
        product_page.view_product_add_to_cart()
        time.sleep(3)
        product_page.continue_shopping()
        product_page.go_to_cart()
        cart_page = CartPage(self.driver)
        total_products_count, product_name = cart_page.total_products_in_cart()
        cart_quantity = cart_page.get_product_details("Men Tshirt")

        expected_product_names = ["Men Tshirt"]
        expected_product_quantity = 4

        assert total_products_count == len(expected_product_names), "Total product count and expected product names do not match"
        assert all(pro in product_name for pro in expected_product_names), "Product names do not match"
        assert cart_quantity == expected_product_quantity, "Cart quantity does not match product quantity"