# import pytest
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service as ChromeService
# from webdriver_manager.chrome import ChromeDriverManager
#
# @pytest.fixture(scope="class")
#
# def setup(request):
#     options = webdriver.ChromeOptions()
#     options.add_experimental_option("detach", True)
#     options.add_experimental_option("prefs", {
#         "credentials_enable_service": False,
#         "profile.password_manager_enabled": False,
#         "profile.password_manager_leak_detection" : False,
#         "autofill.profile_enabled": False,
#         "profile.autofill_profile_enabled" : False,
#         "profile.autofill_address_enabled" : False
#     })
#     driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
#     driver.get("https://automationexercise.com")
#     driver.maximize_window()
#     request.cls.driver = driver
#     yield
#     # driver.quit()


import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager

@pytest.fixture(scope="class")
def setup(request):
    options = webdriver.FirefoxOptions()
    options.set_preference("signon.rememberSignons", False)
    options.set_preference("signon.autofillForms", False)
    options.set_preference("extensions.formautofill.addresses.enabled", False)
    options.set_preference("extensions.formautofill.creditCards.enabled", False)
    options.set_preference("privacy.trackingprotection.enabled", True)
    options.set_preference("dom.webnotifications.enabled", False)
    options.set_preference("dom.push.enabled", False)
    options.set_preference("permissions.default.desktop-notification", 2)

    driver = webdriver.Firefox(
        options=options,
        service=FirefoxService(GeckoDriverManager().install())
    )
    driver.get("https://automationexercise.com")
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()
