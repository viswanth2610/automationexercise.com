from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):

    # Logo Locator
    LOGO = (By.XPATH, "//img[@alt='Website for automation practice']")

    # Login link
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")

    # Email and password locators
    LOGIN_EMAIL = (By.XPATH, "//input[@data-qa='login-email']")
    LOGIN_PASSWORD = (By.XPATH, "//input[@data-qa='login-password']")
    LOGIN_BUTTON = (By.XPATH, "//button[@data-qa='login-button']")
    LOGOUT_BUTTON = (By.XPATH, "//a[normalize-space()='Logout']")

    # Email error msg
    EMAIL_ERROR = (By.XPATH, "//p[contains(text(), 'incorrect')]")

    def __init__(self, driver):
        super().__init__(driver)

    def verify_page_loaded(self):
        self.page_loaded(self.LOGO)

    def login(self, email, password):
        self.click(self.LOGIN_LINK)
        self.send_text(self.LOGIN_EMAIL, email)
        self.send_text(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

        assert "https://automationexercise.com" in self.driver.current_url, "Login failed due to unexpected error ⚠️"
        print("Successfully logged in ✅")

    def logout(self):
        self.click(self.LOGOUT_BUTTON)

        assert "login" in self.driver.current_url, "Logged out failed due to some unexpected error ⚠️"
        print("Successfully logged out ✅")

    def email_or_password_wrong(self):
        self.get_error_message(self.EMAIL_ERROR)

    def email_validation_error(self):
        self.get_validation_error(self.LOGIN_EMAIL)