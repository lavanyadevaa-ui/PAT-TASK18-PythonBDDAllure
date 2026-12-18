# Zen Portal BDD Automation

Python Selenium automation for Zen Portal using Behave BDD,
Page Object Model (POM), and Allure Reports.

**Application:** https://v2.zenclass.in/login

## Technologies Used

- Python
- Selenium WebDriver
- Behave BDD
- Page Object Model (POM)
- Allure Reports
- Chrome Browser

## Project Structure

```text
PythonBDDAllureProjects/
├── config/
│   └── settings.py
├── locators/
│   ├── login_locators.py
│   └── dashboard_locators.py
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── dashboard_page.py
├── features/
│   ├── login.feature
│   ├── environment.py
│   └── steps/
│       └── login_steps.py
├── scripts/
│   └── export_testcases.py
├── requirements.txt
├── behave.ini
├── run_tests.py
└── README.md
```

## Test Scenarios

1. Successful Login
2. Unsuccessful Login
3. Username Input Validation
4. Password Input Validation
5. Submit Button Validation
6. Logout Functionality

## Logout Workflow

- Login with valid credentials.
- Close both dashboard popups.
- Click the profile icon.
- Select the Logout option.
- Verify successful logout.

## Installation

Create a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
