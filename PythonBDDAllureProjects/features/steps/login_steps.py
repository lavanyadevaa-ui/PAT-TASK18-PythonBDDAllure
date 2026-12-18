"""Step definitions: UI actions are delegated exclusively to page objects."""
from behave import given, when, then
from config import settings

@given('I navigate to the Zen Portal login page')
def open_portal(context):
    context.login_page.open()

@when('I login with valid credentials')
def login_valid(context):
    settings.require_credentials()
    context.login_page.login(settings.USERNAME, settings.PASSWORD)

@when('I login with an invalid password')
def login_invalid(context):
    settings.require_credentials()
    context.login_page.login(settings.USERNAME, settings.INVALID_PASSWORD)

@then('I should be logged in successfully')
def verify_login(context):
    context.login_page.wait_until_logged_in()
    assert not context.login_page.on_login_page(), "Still presenting login form"

@then('the login attempt should be rejected')
def verify_invalid_login(context):
    assert context.login_page.invalid_login_rejected(), "Invalid login was accepted"

@then('the username input should be displayed')
def verify_username(context):
    assert context.login_page.email_is_displayed(), "Username/email input is missing"

@then('the password input should be displayed')
def verify_password(context):
    assert context.login_page.password_is_displayed(), "Password input is missing"

@then('the submit button should be enabled')
def verify_submit(context):
    assert context.login_page.submit_is_enabled(), "Submit button is disabled"

@when('I logout from the Zen Portal')
def logout(context):
    context.dashboard_page.logout()

@then('I should return to the login page')
def verify_logout(context):
    context.dashboard_page.wait_until_logged_out()
    assert context.login_page.on_login_page(), "Cannot see login form after logout"
