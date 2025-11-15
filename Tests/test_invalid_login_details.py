import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage

@pytest.mark.usefixtures("setup")

class TestInvalidLoginDetails:

    def test_invalid_login_details(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        login_page = LoginPage(self.driver)
        login_page.login("rajeswari@gmail.com", "rajeswari@26")
        login_page.email_or_password_wrong()