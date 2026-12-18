from selenium.webdriver.common.by import By


class DashboardLocators:

    # First popup close icon
    POPUP1_CLOSE = (
        By.XPATH,
        "//img[contains(@src,'commonPopupCloseIcon.svg')]"
    )

    # Second popup close button
    POPUP2_CLOSE = (
        By.XPATH,
        "//button[@aria-label='Close popup']"
    )

    # Profile icon
    PROFILE = (
        By.XPATH,
        "//p[contains(@class,'avatar-profile-name')] "
        "| //div[contains(@class,'user-name-div')]"
    )

    # Logout option
    LOGOUT = (
        By.XPATH,
        "//*[normalize-space()='Log out' or normalize-space()='Logout']"
    )