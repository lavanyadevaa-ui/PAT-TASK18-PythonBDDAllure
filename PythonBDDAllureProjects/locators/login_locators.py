"""Centralized locators. Update these if Zen Portal changes its markup."""
from selenium.webdriver.common.by import By

class LoginLocators:
    EMAIL = (By.XPATH, "//input[@type='email' or @name='email' or @placeholder='Enter your mail' or @placeholder='Email']")
    PASSWORD = (By.XPATH, "//input[@type='password']")
    SUBMIT = (By.XPATH, "//button[@type='submit' or normalize-space()='Sign in' or normalize-space()='Login']")
    # A server-side validation message might not exist on every failure.
    ERROR = (By.XPATH, "//*[(@role='alert' or contains(@class,'error') or contains(@class,'invalid')) and normalize-space()]")
