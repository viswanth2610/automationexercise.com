from itertools import count

import pytest

from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage

@pytest.mark.usefixtures("setup")

class TestViewBrandsProducts:

    def test_view_brands_products(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        products_page = ProductsPage(self.driver)
        products_page.products()
        count, products_names = products_page.sort_by_brand("Polo")
        expected_product_names = ["Blue Top","Fancy Green Top","Green Side Placket Detail T-Shirt","Premium Polo T-Shirts","Soft Stretch Jeans","Grunt Blue Slim Fit Jeans"]

        assert count == len(expected_product_names), f"Expected {len(expected_product_names)} products but got {count}"
        assert all(pro in products_names for pro in expected_product_names), f"{products_names} does not contain {expected_product_names}"