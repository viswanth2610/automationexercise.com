import pytest
from Pages.CartPage import CartPage
from Pages.HomePage import HomePage


@pytest.mark.usefixtures("setup")

class TestSubscriptionCartPage:

    def test_cart_subscription_page(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        cart_page = CartPage(self.driver)
        cart_page.subscription("viswanth26102@gmail.com")