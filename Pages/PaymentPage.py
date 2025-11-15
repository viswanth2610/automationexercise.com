import os

from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class PaymentPage(BasePage):
    NAME_ON_CARD = (By.XPATH, "//input[@name='name_on_card']")
    CARD_NUMBER = (By.XPATH, "//input[@name='card_number']")
    CVV = (By.XPATH, "//input[@placeholder='ex. 311']")
    EXPIRATION_MONTH = (By.XPATH, "//input[@placeholder='MM']")
    EXPIRE_YEAR = (By.XPATH, "//input[@placeholder='YYYY']")

    INVOICE = (By.XPATH, "//a[normalize-space()='Download Invoice']")
    CONTINUE = (By.XPATH, "//a[normalize-space()='Continue']")

    PAY_AND_CONFIRM = (By.XPATH, "//button[@data-qa='pay-button']")


    def enter_payment_details(self, name, number, cvv, expiration_month, expiration_year):
        self.send_text(self.NAME_ON_CARD, name)
        self.send_text(self.CARD_NUMBER, number)
        self.send_text(self.CVV, cvv)
        self.send_text(self.EXPIRATION_MONTH, expiration_month)
        self.send_text(self.EXPIRE_YEAR, expiration_year)
        self.click(self.PAY_AND_CONFIRM)

        assert "Order Placed!" in self.driver.page_source, "Something went wrong. Please try again later."
        print("Order Placed!")

    def download_invoice(self):
        self.click(self.INVOICE)
        print("Invoice Downloaded! check in your file manager")

    def con(self):
        self.click(self.CONTINUE)

    def verify_file_downloaded(self, download_path, file_name):
        files = os.listdir(download_path)
        for file in files:
            if file_name in file:
                print(f"{file} dowloaded successfully")
                file_path = os.path.abspath(file)
                print(f"file path is {file_path}")
                return True

        print("file was not downloaded")
        return False