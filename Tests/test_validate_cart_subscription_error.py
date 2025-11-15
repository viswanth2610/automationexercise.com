import pytest
from Pages.CartPage import CartPage
from Pages.HomePage import HomePage


@pytest.mark.usefixtures("setup")

class TestValidateCartSubscriptionError:

    def test_validation_cart_subscription_error(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        cart_page = CartPage(self.driver)
        cart_page.verify_email_validation_error("viswanth")