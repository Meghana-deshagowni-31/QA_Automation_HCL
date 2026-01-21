import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import get_logger

logger = get_logger()


@pytest.fixture
def driver():
    """
    Pytest fixture to launch and quit browser.
    This runs before and after every test automatically.
    """
    logger.info("Launching Chrome browser")

    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # Enable if you want headless execution

    driver = webdriver.Chrome(options=options)

    # Small implicit wait (explicit waits will still be used in framework)
    driver.implicitly_wait(2)

    yield driver

    logger.info("Closing browser")
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    This hook runs after every test.
    If a test FAILS, it will automatically take a screenshot.
    """
    outcome = yield
    report = outcome.get_result()

    driver = item.funcargs.get("driver", None)

    if report.when == "call" and report.failed and driver:
        os.makedirs("reports/screenshots", exist_ok=True)
        screenshot_name = (
            f"reports/screenshots/{item.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        )
        driver.save_screenshot(screenshot_name)

        logger.error(f"Screenshot saved: {screenshot_name}")
