import pytest

from Pages.CartPage import CartPage
from Pages.LoginPage import LoginPage
from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage

@pytest.mark.usefixtures("setup")

class TestAddressDetailsCheckoutPage:

    def test_address_details_checkout_page(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth261020@gmail.com", "viswanth@26")
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.go_to_cart()
        cart_page = CartPage(self.driver)
        cart_page.proceed_to_checkout()
        delivery_details = cart_page.get_deliver_address()
        billing_details = cart_page.get_billing_address()
        expected_delivery_details = ["Mr. vellanki viswanth", "NA", "NA", "NA", "Kavali Andhra Pradesh 524223", "India", "6305662288"]

        assert all(details in delivery_details for details in expected_delivery_details), "Delivery details not matched"
        assert billing_details == delivery_details, "Billing details and delivery details are not matched"

