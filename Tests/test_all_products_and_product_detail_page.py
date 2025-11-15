import pytest

from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage

@pytest.mark.usefixtures("setup")

class TestAllProductsAndProductDetailPage:

    def test_all_products_and_product_detail_page(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        products_page = ProductsPage(self.driver)
        products_page.products()
        products_page.product_list_visible()
        products_page.view_product("Blue Top")
        products_page.display_product_details()