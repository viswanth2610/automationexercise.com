import pytest
from selenium.webdriver.support.wait import WebDriverWait

from Pages.HomePage import HomePage
from Pages.SignupPage import SignupPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("setup")

class TestRegisterExistingEmail:

    def test_register_existing_email(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        signup_page = SignupPage(self.driver)
        signup_page.signup_for_errors_check("viswanth", "viswanth261020@gmail.com")
        signup_page.email_or_password_error()