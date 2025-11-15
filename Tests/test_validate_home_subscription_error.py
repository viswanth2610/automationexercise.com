import pytest
from webdriver_manager.core import driver

from Pages.HomePage import HomePage

@pytest.mark.usefixtures("setup")

class TestValidateSubscriptionError:

    def test_validate_subscription_error(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        home_page.verify_email_validation_error("viswanth26")