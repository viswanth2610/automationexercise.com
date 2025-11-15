import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage
from Pages.PaymentPage import PaymentPage
from Pages.ProductsPage import ProductsPage
from Pages.CartPage import CartPage

@pytest.mark.usefixtures("setup")

class TestDownloadInvoiceAfterPurchase:

    def test_download_invoice_after_purchase(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth261020@gmail.com", "viswanth@26")
        product_page = ProductsPage(self.driver)
        product_page.products()
        product_page.add_to_cart("Blue Top")
        product_page.go_to_cart()
        cart_page = CartPage(self.driver)
        cart_page.proceed_to_checkout()
        cart_page.comment("This is a testing website and i am learning the selenium with automation")
        cart_page.place_order()
        payment_page = PaymentPage(self.driver)
        payment_page.enter_payment_details("viswa", "11111111111", "111", "1", "1111")
        payment_page.download_invoice()
        payment_page.verify_file_downloaded(r"C:\Users\vella\Downloads", "invoice.txt")