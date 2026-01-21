import pytest
from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger()

LOGIN_URL = "https://the-internet.herokuapp.com/login"


@pytest.mark.parametrize("username,password,expected", [
    ("tomsmith", "SuperSecretPassword!", "success"),
    ("tomsmith", "wrongpass", "error"),
    ("wronguser", "SuperSecretPassword!", "error"),
    ("", "", "error"),
])
def test_login(driver, username, password, expected):
    logger.info(f"Login test started | username={username} expected={expected}")

    page = LoginPage(driver)
    page.open(LOGIN_URL)
    page.login(username, password)

    if expected == "success":
        assert "secure" in driver.current_url.lower()
    else:
        assert "invalid" in page.get_message().lower()
