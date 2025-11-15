import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage
from Pages.ProductsPage import ProductsPage
from Pages.CartPage import CartPage

@pytest.mark.usefixtures("setup")

class TestRemoveProductsFormCart:

    def test_remove_products_form_cart_success(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth261020@gmail.com", "viswanth@26")
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.add_to_cart("Blue Top")
        products_page.continue_shopping()
        cart_page = CartPage(self.driver)
        cart_page.open_cart()
        cart_page.delete_product("Blue Top")
