import pytest

from Pages.HomePage import HomePage
from Pages.TCasesPage import TCasesPage

@pytest.mark.usefixtures("setup")

class TestTCasesPage:

    def test_t_cases_page(self):
        home_page = HomePage(self.driver)
        home_page.verify_home_page_loaded()
        testcases_page = TCasesPage(self.driver)
        testcases_page.t_cases_page()
