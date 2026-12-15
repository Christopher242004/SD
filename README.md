# SauceDemo Automated Testing Project

Automated UI and functional tests for https://www.saucedemo.com/ using Python, Selenium WebDriver, and Pytest.

## Requirements
- Python 3.10 or newer recommended
- Google Chrome
- VS Code (or another Python IDE)

## Setup (Windows PowerShell)
1. Open this project folder in VS Code.
2. Create a virtual environment:

   `py -m venv .venv`

3. Activate it:

   `.venv\\Scripts\\Activate.ps1`

   If PowerShell blocks activation, use Command Prompt and run `.venv\\Scripts\\activate.bat`.

4. Install packages:

   `python -m pip install --upgrade pip`

   `pip install -r requirements.txt`

5. Run all tests:

   `pytest`

6. Generate an HTML report:

   `pytest --html=reports/test_report.html --self-contained-html`

   Create the reports folder first if it does not exist:

   `mkdir reports`

## Project Structure
- `config/`: URL, credentials, and shared configuration
- `pages/`: Page Object Model classes
- `tests/`: automated test cases
- `utilities/`: reusable workflows/helpers
- `screenshots/`: screenshots captured for failed tests
- `reports/`: HTML execution reports
- `DOCUMENTATION/`: project documents and templates
- `TEST_CASES/`: test case register

## Test Accounts
- standard_user
- locked_out_user
- problem_user
- performance_glitch_user
- error_user
- visual_user

Password: `secret_sauce`

Use `standard_user` for normal functional tests. Special accounts may intentionally behave differently.

## Notes
- Selenium Manager generally manages ChromeDriver automatically in current Selenium versions.
- Keep Chrome updated.
- Do not use fixed `time.sleep()` delays; the page objects use explicit waits.
- Review every failed test. A test failure does not automatically mean the website has a defect.
- The included test suite is a starter implementation. Run it in your environment, inspect results, and adjust only after understanding the cause.
- Replace all template/placeholder information with your own actual details before submission.
