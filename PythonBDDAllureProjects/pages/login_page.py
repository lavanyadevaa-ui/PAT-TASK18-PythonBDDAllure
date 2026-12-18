"""POM for Zen Portal sign-in."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.settings import URL, TIMEOUT
from locators.login_locators import LoginLocators as L
from pages.base_page import BasePage

class LoginPage(BasePage):
    def open(self):
        self.driver.get(URL)
        self.visible(L.EMAIL)

    def login(self, username, password):
        self.type_text(L.EMAIL, username)
        self.type_text(L.PASSWORD, password)
        self.click(L.SUBMIT)

    def email_is_displayed(self):
        return self.visible(L.EMAIL).is_displayed()

    def password_is_displayed(self):
        return self.visible(L.PASSWORD).is_displayed()

    def submit_is_enabled(self):
        return self.visible(L.SUBMIT).is_enabled()

    def on_login_page(self):
        return self.is_visible(L.EMAIL)

    def wait_until_logged_in(self):
        try:
            WebDriverWait(self.driver, TIMEOUT).until(
                lambda d: not self.on_login_page() and '/login' not in d.current_url.lower()
            )
        except TimeoutException as exc:
            raise AssertionError("Login page remained visible; verify credentials/locators and portal responses") from exc

    def invalid_login_rejected(self):
        # After an invalid submit, login form must remain; notice is optional.
        try:
            WebDriverWait(self.driver, TIMEOUT).until(
                lambda d: self.on_login_page() or self.is_visible(L.ERROR, timeout=1)
            )
        except TimeoutException as exc:
            raise AssertionError("Invalid login was not visibly rejected") from exc
        return self.on_login_page() and '/dashboard' not in self.driver.current_url.lower()
