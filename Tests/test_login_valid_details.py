import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage

@pytest.mark.usefixtures("setup")

class TestLoginValidateDetails:

    def test_valid_login_details(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("viswanth261020@gmail.com", "viswanth@26")
        login_page.logout()