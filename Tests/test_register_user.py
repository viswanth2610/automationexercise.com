import pytest
from Pages.HomePage import HomePage
from Pages.SignupPage import SignupPage

@pytest.mark.usefixtures("setup")

class TestSignupPage:

    def test_register_user(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        signup_page = SignupPage(self.driver)
        signup_page.signup("viswanth", "viswanth26102227772222222@gmail.com")
        signup_page.title("mr.")
        signup_page.account_information("viswanth@26", "26", "October", "2002", True, True)
        signup_page.address_information("vellanki", "viswanth", "NA", "NA", "NA", "India","Andhra Pradesh", "Kavali", "524223", "6305662288")
        signup_page.create_account()
        signup_page.con()
        signup_page.delete_account()
        signup_page.con()


