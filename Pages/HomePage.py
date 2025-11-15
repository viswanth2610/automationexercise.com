from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

class HomePage(BasePage):
    LOGO = (By.XPATH, "//img[@alt='Website for automation practice']")

    SUBSCRIPTION = (By.XPATH, "//input[@placeholder='Your email address']")
    SUBSCRIPTION_BUTTON = (By.ID, "subscribe")

    def __init__(self, driver):
        super().__init__(driver)

    def verify_home_page_loaded(self):
        self.wait_for_page_load(self.LOGO)

    def subscription(self, email):
        self.send_text(self.SUBSCRIPTION, email)
        self.click(self.SUBSCRIPTION_BUTTON)

        assert "You have been successfully subscribed!" in self.driver.page_source, "kindly check with your email"
        print("Successfully subscribed! ✉️")

    def verify_email_validation_error(self, email):
        self.send_text(self.SUBSCRIPTION, email)
        self.get_validation_error(self.SUBSCRIPTION)

    def recommended_items_to_cart(self):
        rows = self.driver.find_elements(By.XPATH, f"//div[@class='item active']//div[@class='productinfo text-center']")
        count = len(rows)
        print(count)
        product_names = []
        try:
            for row in rows:
                product_element = row.find_element(By.XPATH, ".//p")
                name = product_element.text
                product_names.append(name)
        except:
            print("Unknown Product Name")
            return count, product_names
