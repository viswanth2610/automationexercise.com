import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage
from Pages.PaymentPage import PaymentPage
from Pages.ProductsPage import ProductsPage
from Pages.CartPage import CartPage
from Pages.SignupPage import SignupPage


@pytest.mark.usefixtures("setup")

class TestLoginBeforeCheckout:

    def test_login_before_checkout(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth26102222222222@gmail.com", "viswanth@26")
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.add_to_cart("Blue Top")
        products_page.continue_shopping()
        products_page.add_to_cart("Men Tshirt")
        products_page.continue_shopping()
        cart_page = CartPage(self.driver)
        cart_page.open_cart()
        cart_page.proceed_to_checkout()
        cart_page.comment("I am testing this page")
        cart_page.place_order()
        payment_page = PaymentPage(self.driver)
        payment_page.enter_payment_details("viswanth", "222222222222", "222", "2", "2222")
        payment_page.download_invoice()
        payment_page.verify_file_downloaded(r"C:\Users\vella\Downloads", "invoice.txt")
        payment_page.con()
        # signup_page = SignupPage(self.driver)
        # signup_page.delete_account()