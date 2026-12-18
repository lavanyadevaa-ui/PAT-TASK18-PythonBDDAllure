"""Object-oriented Selenium actions with explicit waits and useful errors."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.settings import TIMEOUT

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except (TimeoutException, NoSuchElementException) as exc:
            raise AssertionError(f"Element did not become visible: {locator}") from exc

    def click(self, locator):
        try:
            return self.wait.until(EC.element_to_be_clickable(locator)).click()
        except (TimeoutException, NoSuchElementException) as exc:
            raise AssertionError(f"Element was not clickable: {locator}") from exc

    def type_text(self, locator, text):
        element = self.visible(locator)
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator, timeout=3):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator)).is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False
