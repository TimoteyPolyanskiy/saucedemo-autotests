import shutil

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from utils.config import HEADLESS


def _chrome_options():
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    # Chrome's password-leak popup can cover the page after login on saucedemo.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    return options


def _chrome_service():
    # Docker/Jenkins and Linux machines have chromedriver in PATH;
    # elsewhere webdriver-manager downloads a driver matching Google Chrome.
    driver_path = shutil.which("chromedriver")
    if driver_path is None:
        from webdriver_manager.chrome import ChromeDriverManager  # pylint: disable=import-outside-toplevel
        driver_path = ChromeDriverManager().install()
    return Service(driver_path)


@pytest.fixture
def driver():
    browser = webdriver.Chrome(service=_chrome_service(), options=_chrome_options())
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):  # pylint: disable=unused-argument
    """Attach a screenshot to the Allure report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.fixturenames:
        browser = item.funcargs["driver"]
        allure.attach(browser.get_screenshot_as_png(), name="screenshot",
                      attachment_type=allure.attachment_type.PNG)
