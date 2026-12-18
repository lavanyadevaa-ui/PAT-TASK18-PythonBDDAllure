"""Behave hooks: browser is isolated per scenario; failures get screenshots."""
import os
from pathlib import Path
import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from config.settings import HEADLESS
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def before_scenario(context, scenario):
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,900")
    context.driver = webdriver.Chrome(options=options)
    context.driver.maximize_window() if not HEADLESS else None
    context.login_page = LoginPage(context.driver)
    context.dashboard_page = DashboardPage(context.driver)

def after_scenario(context, scenario):
    driver = getattr(context, "driver", None)
    if driver is None:
        return
    try:
        if scenario.status.name == "failed":
            screenshot = driver.get_screenshot_as_png()
            allure.attach(screenshot, name="Failure screenshot", attachment_type=AttachmentType.PNG)
            path = Path("reports/screenshots")
            path.mkdir(parents=True, exist_ok=True)
            safe_name = "".join(c if c.isalnum() else "_" for c in scenario.name)[:65]
            (path / f"{safe_name}.png").write_bytes(screenshot)
    except WebDriverException:
        pass
    finally:
        driver.quit()
