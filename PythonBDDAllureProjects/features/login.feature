Feature: Zen Portal authentication and logout
  As a Zen Portal user
  I want to validate authentication controls and sign-out

  @TC01 @positive
  Scenario: Successful login
    Given I navigate to the Zen Portal login page
    When I login with valid credentials
    Then I should be logged in successfully

  @TC02 @negative
  Scenario: Unsuccessful login
    Given I navigate to the Zen Portal login page
    When I login with an invalid password
    Then the login attempt should be rejected

  @TC03 @ui
  Scenario: Username input validation
    Given I navigate to the Zen Portal login page
    Then the username input should be displayed

  @TC04 @ui
  Scenario: Password input validation
    Given I navigate to the Zen Portal login page
    Then the password input should be displayed

  @TC05 @ui
  Scenario: Submit button validation
    Given I navigate to the Zen Portal login page
    Then the submit button should be enabled

  @TC06 @logout
  Scenario: Logout functionality
    Given I navigate to the Zen Portal login page
    When I login with valid credentials
    Then I should be logged in successfully
    When I logout from the Zen Portal
    Then I should return to the login page
