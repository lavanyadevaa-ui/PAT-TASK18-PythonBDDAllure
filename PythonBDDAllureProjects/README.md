# Zen Portal Python BDD Automation

Selenium + Behave + Page Object Model + Allure. Six scenarios are in `features/login.feature`.

## Setup (Windows PowerShell / PyCharm terminal)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and supply your own **valid** `ZEN_USERNAME` and `ZEN_PASSWORD`. Never upload `.env` to GitHub. Chrome must be installed. Selenium Manager normally resolves a compatible driver.

## Run and generate outputs

```powershell
python scripts/export_testcases.py
python run_tests.py
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

`allure` requires the **Allure command-line tool** to be installed separately (and a compatible Java runtime for Allure 2). See https://allurereport.org/docs/ . `pip install allure-behave` alone does not install the CLI.

Outputs:
- `reports/test_cases.html` and `reports/test_cases.json`: test-case catalog (generated without browser access).
- `reports/execution.json`: actual Behave execution results.
- `reports/allure-report/index.html`: Allure-generated HTML report, after running `allure generate`.
- `reports/screenshots/`: failure evidence.

## Run only UI checks

```powershell
python -m behave --tags=@ui
```

## GitHub upload

```powershell
git init
git add .
git commit -m "Add Zen Portal Behave POM framework"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

Create the empty GitHub repository first and replace the URL. `.env` and generated reports are ignored. Submit the created repository URL in the Guvi portal.

## Important assumptions

Target is `https://v2.zenclass.in/login`, which currently presents an Email, Password, Sign in form. CSS/XPath selectors, authenticated state, and profile/logout flow could change. Confirm them in Chrome DevTools and modify only `locators/` and the page objects if required. This template has not been run against an authenticated account. The valid-login check is based on absence of the login form and leaving `/login`, not on a guaranteed dashboard route. The invalid-login check ensures the login form remains present. If the app supports mixed login states or multi-factor login, add corresponding app-specific checks.
