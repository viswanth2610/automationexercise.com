import pytest
from unicodedata import category

from Pages.HomePage import HomePage
from Pages.ProductsPage import ProductsPage


@pytest.mark.usefixtures("setup")

class TestViewCategory:

    def test_view_category_products(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        products_page = ProductsPage(self.driver)
        products_page.products()
        count, product_names = products_page.category("Women", "Dress")
        expected_product_names = ["Sleeveless Dress", "Stylish Dress", "Rose Pink Embroidered Maxi Dress"]

        assert count == len(expected_product_names), "Count was not matched with the expected count"
        assert all(pro in product_names for pro in expected_product_names), "products was not matched with the expected products"

        count, product_names = products_page.category("Men", "Tshirts")
        expected_product_names = ["Men Tshirt", "Pure Cotton V-Neck T-Shirt", "Green Side Placket Detail T-Shirt", "Premium Polo T-Shirts", "Pure Cotton Neon Green Tshirt", "GRAPHIC DESIGN MEN T SHIRT - BLUE"]

        assert count == len(expected_product_names), "Count was not matched with the expected count"
        assert all(pro in product_names for pro in expected_product_names), "products was not matched with the expected products"