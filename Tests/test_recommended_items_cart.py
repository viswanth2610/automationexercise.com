import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage

@pytest.mark.usefixtures("setup")

class TestRecommendedItemsToCart:

    def test_recommended_items_cart(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.send_text("viswanth261020@gmail.com", "viswanth@26")
