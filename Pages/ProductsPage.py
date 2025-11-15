from itertools import product

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class ProductsPage(BasePage):
    # Products link
    PRODUCTS_LINK = (By.XPATH, "//a[@href='/products']")

    PRODUCT_LIST_VISIBLE = (By.XPATH, "//div[@class='container']")

    # Search for product
    SEARCH_PRODUCT = (By.XPATH, "//input[@id='search_product']")
    SEARCH_BUTTON = (By.XPATH, "//button[@id='submit_search']")

    # Enter the quantity
    QUANTITY = (By.XPATH, "//input[@id='quantity']")

    # Product details
    PRODUCT_NAME = (By.XPATH, "//div[@class='product-information']/h2")
    PRODUCT_PRICE = (By.XPATH, "//div[@class='product-information']//span/span")
    PRODUCT_AVAILABILITY = (By.XPATH, "//div[@class='product-information']//p[b[contains(text(),'Availability')]]")
    PRODUCT_CONDITION = (By.XPATH, "//div[@class='product-information']//p[b[contains(text(),'Condition')]]")
    PRODUCT_BRAND = (By.XPATH, "//div[@class='product-information']//p[b[contains(text(),'Brand')]]")

    # View products add to cart
    VIEW_PRODUCTS_ADD_CART = (By.XPATH, "//button[normalize-space()='Add to cart']")

    # Continue shopping
    CONTINUE_SHOPPING = (By.XPATH, "//button[normalize-space()='Continue Shopping']")

    # Go to cart
    CART_LINK = (By.XPATH, "//a[@href='/view_cart']")

    # Category
    CATEGORY = (By.XPATH, "//a[normalize-space()='Women']")
    DRESS = (By.XPATH, "//div[@id='Women']//a[contains(text(),'Dress')]")

    # Write review for a product
    NAME = (By.XPATH, "//input[@placeholder='Your Name']")
    EMAIL = (By.XPATH, "//input[@placeholder='Email Address']")
    REVIEW = (By.XPATH, "//textarea[@id='review']")
    SUBMIT = (By.XPATH, "//button[@id='button-review']")


    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)

    def products(self):
        self.click(self.PRODUCTS_LINK)

        assert "products" in self.driver.current_url, "please try again by clicking on products link"
        print("You have navigated to products page successfully ✅")

    def product_list_visible(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.PRODUCT_LIST_VISIBLE))
            print("Product List Visible ✅")
        except TimeoutException as e:
            print(e)

    def view_product(self, product_name):
        xpath = f"//p[text()='{product_name}']/following::a[text()='View Product'][1]"
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block : 'center'});", element)

        try:
            element.click()
            print(f"product {product_name} successfully viewed")
        except:
            self.driver.execute_script("arguments[0].click();", element)
            print(f"product {product_name} failed to view")

    def add_to_cart(self, product_name):
        xpath = f"//p[text()='{product_name}']/following-sibling::a[contains(text(),'Add to cart')]"
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block : 'center'});", element)

        try:
            element.click()
            print(f"product {product_name} successfully added to cart")
        except:
            self.driver.execute_script("arguments[0].click();", element)
            print(f"product {product_name} failed to added to cart")

    def enter_quantity(self, quantity):
        self.send_text(self.QUANTITY, quantity)

    def display_product_details(self):
        product_name = self.driver.find_element(*self.PRODUCT_NAME).text
        product_price = self.driver.find_element(*self.PRODUCT_PRICE).text
        product_availability = self.driver.find_element(*self.PRODUCT_AVAILABILITY).text
        product_condition = self.driver.find_element(*self.PRODUCT_CONDITION).text
        product_brand = self.driver.find_element(*self.PRODUCT_BRAND).text
        print(f"Product Name: {product_name}")
        print(f"Product Price: {product_price}")
        print(f"{product_availability}")
        print(f"{product_condition}")
        print(f"{product_brand}")

    def search_product(self, product_name):
        self.send_text(self.SEARCH_PRODUCT, product_name)
        self.click(self.SEARCH_BUTTON)
        xpath = "//div[@class='col-sm-4']//div[@class='productinfo text-center']"
        total = self.driver.find_elements(By.XPATH, xpath)
        total_matched_products = len(total)
        print(f"Total products found with the given input : {product_name} are {total_matched_products}")


    def view_product_add_to_cart(self):
        self.click(self.VIEW_PRODUCTS_ADD_CART)
        product_name = self.driver.find_element(*self.PRODUCT_NAME).text
        print(f"{product_name} added to cart")

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def go_to_cart(self):
        try:
            self.click(self.CART_LINK)

            assert "view_cart" in self.driver.current_url, "please try again by clicking on cart link"
            print("You have landed on the cart page successfully")
        except TimeoutException as e:
            print(e)

    def category(self, category_name, subcategory_name):
        category_xpath = f"//a[contains(., '{category_name}')]"
        category_element = self.wait.until(EC.element_to_be_clickable((By.XPATH, category_xpath)))
        category_element.click()
        print(f"Clicked on category: {category_name}")
        subcategory_xpath = f"//div[@id='{category_name}']//a[contains(., '{subcategory_name}')]"
        subcategory_element = self.wait.until(EC.element_to_be_clickable((By.XPATH, subcategory_xpath)))
        subcategory_element.click()
        print(f"Clicked on subcategory: {subcategory_name}")

        rows = self.driver.find_elements(By.XPATH, "//div[@class='col-sm-4']//div[@class='productinfo text-center']")
        count = len(rows)
        print(f"Total items found : {count}")
        product_names = []
        for row in rows:
            try:
                element = row.find_element(By.XPATH, ".//p")
                name = element.text
                product_names.append(name)
                print(f"Product Name: {name}")
            except:
                print("Unknown product")
        return count, product_names

    def sort_by_brand(self, brand_name):
        xpath = f"//div[@class='brands-name']//a[contains(., '{brand_name}')]"
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.click()
        rows = self.driver.find_elements(By.XPATH, "//div[@class='col-sm-4']//div[@class='productinfo text-center']")
        count = len(rows)
        print(f"Total items found : {count}")
        product_names = []
        for row in rows:
            try:
                element = row.find_element(By.XPATH, ".//p")
                name = element.text
                product_names.append(name)
                print(f"Product Name: {name}")
            except:
                print("Unknown product")
        return count, product_names

    def search_products_add_to_cart(self):
        rows = self.driver.find_elements(By.XPATH, "//div[@class='col-sm-4']//div[@class='productinfo text-center']")
        for row in rows:
            try:
                name = row.find_element(By.XPATH, ".//p")
                product_name = name.text
                products_element = row.find_element(By.XPATH, ".//a[contains(., 'Add to cart')]")
                products_element.click()
                print(f"{product_name} added to cart")
                self.continue_shopping()
            except TimeoutException as e:
                print(e)

    def add_review(self, name, email, review):
        self.send_text(self.NAME, name)
        self.send_text(self.EMAIL, email)
        self.send_text(self.REVIEW, review)
        self.click(self.REVIEW)

        assert "you for" in self.driver.page_source, "Review not sent"