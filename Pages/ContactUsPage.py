import os.path
from site import abs_paths

from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class ContactUsPage(BasePage):
    CONTACT_US_LINK = (By.XPATH, "//a[normalize-space()='Contact us']")
    NAME = (By.NAME, "name")
    EMAIL = (By.NAME, "email")
    SUBJECT = (By.NAME, "subject")
    MESSAGE = (By.NAME, "message")
    UPLOAD = (By.NAME, "upload_file")
    SUBMIT = (By.NAME, "submit")

    def __init__(self, driver):
        super().__init__(driver)

    def contactus(self, name, email, subject, message, upload_file):
        self.click(self.CONTACT_US_LINK)
        assert "Get In Touch" in self.driver.page_source, "Try again by clicking the contact us button"
        print("Contact us form opend successfully \nNow enter the details for further process")
        self.send_text(self.NAME, name)
        self.send_text(self.EMAIL, email)
        self.send_text(self.SUBJECT, subject)
        self.send_text(self.MESSAGE, message)
        if not os.path.exists(upload_file):
            with open(upload_file, "w") as f:
                f.write("test file created successfully")
                print("File created successfully")
        self.send_text(self.UPLOAD, upload_file)

        print(f"File {upload_file} has been uploaded")

    def submit(self):
        self.click(self.SUBMIT)
        alert = self.driver.switch_to.alert
        alert.accept()

        assert "Success! Your details have been submitted successfully" in self.driver.page_source, "Opps something went wrong ⚠️"

