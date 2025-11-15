import pytest
from Pages.HomePage import HomePage

@pytest.mark.usefixtures("setup")

class TestHomePageSubscription:

    def test_home_page_subscription(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        home_page.subscription("viswanth26@gmail.com")