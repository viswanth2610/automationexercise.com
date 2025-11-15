from selenium.common import TimeoutException

from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.LoginPage import LoginPage
class CartPage(BasePage):

    # Link for cart
    CART_LINK = (By.XPATH, "//a[normalize-space()='Cart']")

    # Link for checkout
    CHECKOUT_LINK = (By.XPATH, "//a[normalize-space()='Proceed To Checkout']")

    SUBSCRIPTION = (By.XPATH, "//input[@placeholder='Your email address']")
    SUBSCRIPTION_BUTTON = (By.ID, "subscribe")

    # proceed to check out
    PROCEED_TO_CHECKOUT = (By.XPATH, "//a[normalize-space()='Proceed To Checkout']")

    # Register/ Login while check out
    REGISTER_OR_LOGIN = (By.XPATH, "//u[normalize-space()='Register / Login']")

    # Comment
    COMMENT = (By.XPATH, "//textarea[@name='message']")

    # Place order
    PLACE_OREDR = (By.XPATH, "//a[normalize-space()='Place Order']")



    def __init__(self, driver):
        super().__init__(driver)

    def open_cart(self):
        self.click(self.CART_LINK)

    def get_product_details(self, product_name):
        xpath = f"//a[text()='{product_name}']/../../..//td[@class='cart_price']/p"
        # xpath = f"//a[text()='{product_name}']/ancestor::tr//td[@class='cart_price']/p"
        print(f"{product_name} details:")
        product_price = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_price)
        print(f"product price is {product_price.text}")

        xpath = f"//a[text()='{product_name}']/ancestor::tr//td[@class='cart_quantity']/button"
        product_quantity = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_quantity)
        print(f"product quantity is {product_quantity.text}")

        xpath = f"//a[text()='{product_name}']/ancestor::tr//td[@class='cart_total']/p[@class='cart_total_price']"
        product_total_price = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_total_price)
        print(f"product Total Price is {product_total_price.text}")

        return int(product_quantity.text)

    def total_products_in_cart(self):
        try:
            rows = self.driver.find_elements(By.XPATH, "//td[@class ='cart_product']")
            count = len(rows)
            print(f"Total number of products in 🛒 is {count}")
            product_names = []
            for row in rows:
                try:
                    name_element = row.find_element(By.XPATH, "..//td[@class='cart_description']/h4/a")
                    product_name = name_element.text.strip()
                    product_names.append(product_name)
                except:
                    product_names.append("Unknown Product")
            print(product_names)

            for name in product_names:
                print(f"{name}: This product is in cart")
            print(product_names)
            return count, product_names

        except TimeoutException as e:
            print(e)
            return 0, []

    def check_out(self):
        try:
            self.click(self.CHECKOUT_LINK)
        except TimeoutException as e:
            print(e)


    def delete_product(self, product_name):
        xpath = f"//a[text()='{product_name}']/../../..//a[@class='cart_quantity_delete']"
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

        try:
            element.click()
            print(f"product {product_name} has been deleted")
        except:
            self.driver.execute_script("arguments[0].click();", element)
            print(f"product {product_name} failed to delete")

    def subscription(self, email):
        self.send_text(self.SUBSCRIPTION, email)
        self.click(self.SUBSCRIPTION_BUTTON)

        assert "You have been successfully subscribed!" in self.driver.page_source, "kindly check with your email"
        print("Successfully subscribed! ✉️")

    def verify_email_validation_error(self, email):
        self.send_text(self.SUBSCRIPTION, email)
        self.get_validation_error(self.SUBSCRIPTION)

    def proceed_to_checkout(self):
        self.click(self.PROCEED_TO_CHECKOUT)
        print("You have clicked on proceed to checkout")

    def register_or_login(self):
        self.click(self.REGISTER_OR_LOGIN)
        print("You have clicked on registration or login")

    def comment(self, text):
        self.send_text(self.COMMENT, text)
        print(f"You have entered comment {text}")

    def place_order(self):
        self.click(self.PLACE_OREDR)
        print("You have clicked on place order")

    def get_deliver_address(self):
        delivery_details = []
        name = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[2]")
        delivery_details.append(name.text)
        company = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[3]")
        delivery_details.append(company.text)
        address1 = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[4]")
        delivery_details.append(address1.text)
        address2 = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[5]")
        delivery_details.append(address2.text)
        city = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[6]")
        delivery_details.append(city.text)
        country = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[7]")
        delivery_details.append(country.text)
        phone = self.driver.find_element(By.XPATH, "//ul[@id='address_delivery']//li[8]")
        delivery_details.append(phone.text)
        return delivery_details

    def get_billing_address(self):
        billing_details = []
        name = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[2]")
        billing_details.append(name.text)
        company = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[3]")
        billing_details.append(company.text)
        address1 = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[4]")
        billing_details.append(address1.text)
        address2 = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[5]")
        billing_details.append(address2.text)
        city = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[6]")
        billing_details.append(city.text)
        country = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[7]")
        billing_details.append(country.text)
        phone = self.driver.find_element(By.XPATH, "//ul[@id='address_invoice']//li[8]")
        billing_details.append(phone.text)
        return billing_details
