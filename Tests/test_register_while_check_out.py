import pytest

from Pages.HomePage import HomePage
from Pages.PaymentPage import PaymentPage
from Pages.ProductsPage import ProductsPage
from Pages.CartPage import CartPage
from Pages.SignupPage import SignupPage


@pytest.mark.usefixtures("setup")

class TestRegisterWhileCheckOut:

    def test_register_while_check_out(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.add_to_cart("Men Tshirt")
        products_page.continue_shopping()
        products_page.add_to_cart("Blue Top")
        products_page.continue_shopping()
        cart_page = CartPage(self.driver)
        cart_page.open_cart()
        cart_page.proceed_to_checkout()
        cart_page.register_or_login()
        register_page = SignupPage(self.driver)
        register_page.signup("viswanth", "viswanth26263333326@gmail.com")
        register_page.title("MR.")
        register_page.account_information("viswanth@26","26","October", "2002", True, True)
        register_page.address_information("vellanki", "viswanth", "NA", "NA", "NA", "India", "Andhra Pradesh", "Kavali", "524223", "6305662288")
        register_page.create_account()
        register_page.con()
        cart_page = CartPage(self.driver)
        cart_page.open_cart()
        cart_page.proceed_to_checkout()
        cart_page.comment("This is a test comment")
        cart_page.place_order()
        payment_page = PaymentPage(self.driver)
        payment_page.enter_payment_details("viswanth", "222222222222222", "222", "2", "2222")
        payment_page.download_invoice()
        payment_page.verify_file_downloaded(r"C:\Users\vella\Downloads", "invoice.txt")
        signup_page = SignupPage(self.driver)
        signup_page.delete_account()
        signup_page.con()


