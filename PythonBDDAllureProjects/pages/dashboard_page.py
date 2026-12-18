from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config.settings import TIMEOUT

from locators.dashboard_locators import DashboardLocators as D
from locators.login_locators import LoginLocators as L
from pages.base_page import BasePage


class DashboardPage(BasePage):

    def close_popups(self):

        # Close first popup
        try:
            self.click(D.POPUP1_CLOSE)
            print("First popup closed")

        except AssertionError:
            print("First popup not displayed")

        # Close second popup
        try:
            self.click(D.POPUP2_CLOSE)
            print("Second popup closed")

        except AssertionError:
            print("Second popup not displayed")

    def logout(self):

        # Close both dashboard popups
        self.close_popups()

        # Click profile
        self.click(D.PROFILE)

        # Click logout
        self.click(D.LOGOUT)

        print("Logout clicked successfully")

    def wait_until_logged_out(self):

        try:
            WebDriverWait(
                self.driver,
                TIMEOUT
            ).until(
                lambda driver:
                "/login" in driver.current_url.lower()
                or any(
                    element.is_displayed()
                    for element in driver.find_elements(*L.EMAIL)
                )
            )

            print("Successfully logged out")

        except TimeoutException as exc:
            raise AssertionError(
                "Logout failed: Login page not displayed"
            ) from exc