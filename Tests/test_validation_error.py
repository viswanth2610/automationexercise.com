import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage

@pytest.mark.usefixtures("setup")

class TestValidationError:

    def test_validation_errors(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth", "viswanth@26")
        login_page.email_validation_error()