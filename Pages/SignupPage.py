import time

from selenium.common import TimeoutException

from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class SignupPage(BasePage):
    # Logo Locator
    LOGO = (By.XPATH, "//img[@alt='Website for automation practice']")

    # Signup Locator
    LINK = (By.XPATH, "//a[normalize-space()='Signup / Login']")

    # Locators for signup process
    NAME = (By.XPATH, "//input[@data-qa='signup-name']")
    EMAIL = (By.XPATH, "//input[@data-qa='signup-email']")
    SIGNUP_BUTTON = (By.XPATH, "//button[@data-qa='signup-button']")

    # Locator for Error msg
    ERROR_MSG = (By.XPATH, "//p[normalize-space()='Email Address already exist!']")

    # Locators for Account Information
    TITLE_MR = (By.XPATH, "//label[@for='id_gender1']")
    TITLE_MRS = (By.XPATH, "//label[@for='id_gender2']")
    PASSWORD = (By.XPATH, "//input[@data-qa='password']")
    SELECT_DATE = (By.XPATH, "//select[@data-qa='days']")
    SELECT_MONTH = (By.XPATH, "//select[@data-qa='months']")
    SELECT_YEAR = (By.XPATH, "//select[@data-qa='years']")
    NEWSLETTER = (By.XPATH, "//label[normalize-space()='Sign up for our newsletter!']")
    SPECIAL_OFFERS = (By.XPATH, "//label[normalize-space()='Receive special offers from our partners!']")

    # Locators for Address Information

    FIRST_NAME = (By.XPATH, "//input[@data-qa='first_name']")
    LAST_NAME = (By.XPATH, "//input[@data-qa='last_name']")
    COMPANY = (By.XPATH, "//input[@data-qa='company']")
    ADDRESS = (By.XPATH, "//input[@data-qa='address']")
    ADDRESS2 = (By.XPATH, "//input[@data-qa='address2']")
    COUNTRY = (By.XPATH, "//select[@data-qa='country']")
    STATE = (By.XPATH, "//input[@data-qa='state']")
    CITY = (By.XPATH, "//input[@data-qa='city']")
    ZIPCODE = (By.XPATH, "//input[@data-qa='zipcode']")
    MOBILE_NUMBER = (By.XPATH, "//input[@data-qa='mobile_number']")

    # Create account button Locator
    CREATE_ACCOUNT = (By.XPATH, "//button[@data-qa='create-account']")

    # Locator for continue
    CONTINUE = (By.XPATH, "//a[@data-qa='continue-button']")

    # Locator for account deletion
    DELETE_ACCOUNT = (By.XPATH, "//a[@href = '/delete_account']")

    def __init__(self, driver):
        super().__init__(driver)

    def signup(self, name, email):
        signup_page = SignupPage(self.driver)
        signup_page.click(self.LINK)
        signup_page.send_text(self.NAME, name)
        signup_page.send_text(self.EMAIL, email)
        signup_page.click(self.SIGNUP_BUTTON)

        assert "Enter Account Information" in self.driver.page_source, "Check with the entered mail and password"
        print("Name and Email are validated ✅")
        print("Fill the remaining details now")

    def title(self, title):
        try:
            if title.lower() == "mr.":
                self.click(self.TITLE_MR)
            elif title.lower() == "mrs.":
                self.click(self.TITLE_MRS)
            else:
                print("unknown title")
        except TimeoutException as e:
            print(e)

    def account_information(self, password, date, month, year, is_newsletter_selected, is_special_offers_selected):
        self.send_text(self.PASSWORD, password)
        self.select_dropdown(self.SELECT_DATE, date)
        self.select_dropdown(self.SELECT_MONTH, month)
        self.select_dropdown(self.SELECT_YEAR, year)
        self.toggle_checkbox(self.NEWSLETTER, is_newsletter_selected)
        self.toggle_checkbox(self.SPECIAL_OFFERS, is_special_offers_selected)

    def address_information(self, firstname, lastname, company, address, address2, country, state, city, zipcode, mobile_number):
        self.send_text(self.FIRST_NAME, firstname)
        self.send_text(self.LAST_NAME, lastname)
        self.send_text(self.COMPANY, company)
        self.send_text(self.ADDRESS, address)
        self.send_text(self.ADDRESS2, address2)
        self.select_dropdown(self.COUNTRY, country)
        self.send_text(self.STATE, state)
        self.send_text(self.CITY, city)
        self.send_text(self.ZIPCODE, zipcode)
        self.send_text(self.MOBILE_NUMBER, mobile_number)

    def create_account(self):
        self.click(self.CREATE_ACCOUNT)

        assert "Account Created!" in self.driver.page_source, "Account Not Created ❌"
        print("Account Created! ✅")

    def con(self):
        self.click(self.CONTINUE)

    def delete_account(self):
        self.click(self.DELETE_ACCOUNT)
        assert "Account Deleted!" in self.driver.page_source, "Account Not Deleted"
        print("Account Deleted! ✅")

    def email_or_password_error(self):
        self.get_error_message(self.ERROR_MSG)
        assert "Address already" in self.driver.page_source, "valid details"

    def email_validation_error(self):
        self.get_validation_error(self.EMAIL)

    def validate_all_error_fields(self):
        locators = [
            self.TITLE_MRS,
            self.TITLE_MR,
            self.PASSWORD,
            self.FIRST_NAME,
            self.LAST_NAME,
            self.ADDRESS,
            self.COUNTRY,
            self.STATE,
            self.CITY,
            self.ZIPCODE,
            self.MOBILE_NUMBER,
        ]
        self.get_validation_error(*locators)

    def signup_for_errors_check(self, name, email):
        signup_page = SignupPage(self.driver)
        signup_page.click(self.LINK)
        signup_page.send_text(self.NAME, name)
        signup_page.send_text(self.EMAIL, email)
        signup_page.click(self.SIGNUP_BUTTON)