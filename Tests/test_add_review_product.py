import pytest

from Pages.HomePage import HomePage
from Pages.LoginPage import LoginPage
from Pages.ProductsPage import ProductsPage

@pytest.mark.usefixtures("setup")

class TestAddReviewProduct:

    def test_add_review_product(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.view_product("Blue Top")
        products_page.add_review("viswanth", "viswanth261020@gmail.com", "I am testing this site")

        assert "Thank you for" in self.driver.page_source, "Something went wrong please try again later"
