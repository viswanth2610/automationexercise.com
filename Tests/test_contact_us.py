import pytest
from Pages.ContactUsPage import ContactUsPage
from Pages.HomePage import HomePage

@pytest.mark.usefixtures("setup")

class TestContactUsPage:

    def test_contact_us(self, setup):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        contact_page = ContactUsPage(self.driver)
        contact_page.contactus("viswanth", "viswanth261020@gmail.com", "I am testing the page kindly ignore this", "Testing", r"C:\Users\vella\OneDrive\Documents\Testing1.txt")
        contact_page.submit()
