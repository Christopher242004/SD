import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.config import DEFAULT_TIMEOUT

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    # Selenium Manager normally obtains the compatible ChromeDriver automatically.
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)  # Prefer explicit waits in page objects.
    yield browser
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            os.makedirs("screenshots", exist_ok=True)
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.nodeid)
            browser.save_screenshot(os.path.join("screenshots", f"{safe_name}.png"))
