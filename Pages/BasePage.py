from pyexpat.errors import messages
from selenium.common import TimeoutException
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_page_load(self, locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            assert "Automation Exercise" in self.driver.title, "Page title does not match"
            print("Page is loaded successfully ✅")
        except TimeoutException as e:
            print(f"Page not loaded ❌ error {e}")

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()

    def send_text(self, locator, text):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            element.clear()
            element.send_keys(text)
        except TimeoutException as e:
            print(e)

    def select_dropdown(self, locator, value):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            Select(element).select_by_visible_text(value)
        except TimeoutException as e:
            print(e)

    def toggle_checkbox(self, locator, selected):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            if element.is_selected() != selected:
                element.click()
        except TimeoutException as e:
            print(e)

    def get_error_message(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator)).text
            print(element)
        except TimeoutException as e:
            print(e)

    def get_validation_error(self, *locators):
        try:
            for locator in locators:
                element = self.driver.find_element(*locator)
                validation_error =self.driver.execute_script("return arguments[0].validationMessage;", element)
                if validation_error:
                    field_name = element.get_attribute("placeholder") \
                                 or element.get_attribute("name") \
                                 or element.get_attribute("id") \
                                 or locator[1]
                    print(f"{field_name.capitalize()}: {validation_error}")
        except TimeoutException as e:
            print(e)