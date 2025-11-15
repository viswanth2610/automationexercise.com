import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage
from Pages.ProductsPage import ProductsPage
from Pages.CartPage import CartPage

@pytest.mark.usefixtures("setup")

class TestProductsAndVerifyCartAfetrLogin:

    def test_products_and_verify_cart_afetr_login(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth261020@gmail.com", "viswanth@26")
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.search_product("tshirts")
        products_page.search_products_add_to_cart()
        products_page.go_to_cart()
        cart_page = CartPage(self.driver)
        count, product_names = cart_page.total_products_in_cart()
        expected_products = ["Men Tshirt", "Pure Cotton V-Neck T-Shirt", "Green Side Placket Detail T-Shirt", "Premium Polo T-Shirts", "Pure Cotton Neon Green Tshirt", "GRAPHIC DESIGN MEN T SHIRT - BLUE"]

        assert count == len(expected_products), f"expected count {len(expected_products)} does not matched with the count {count}"
        assert all(pro in product_names for pro in expected_products), "some of the products are missing in the cart"

