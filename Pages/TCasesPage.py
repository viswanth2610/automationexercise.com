from Pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class TCasesPage(BasePage):

    TESTCASE_LINK = (By.XPATH, '//a[@href="/test_cases"]')

    def __init__(self, driver):
        super().__init__(driver)

    def t_cases_page(self):
        self.click(self.TESTCASE_LINK)

        assert "test_cases" in self.driver.current_url, "Please try again by clicking on test cases"
        print("you have navigated to TetsCasesPage successfully ✅")