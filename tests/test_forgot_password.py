from pages.forgot_password_page import ForgotPasswordPage
from utils.logger import get_logger

logger = get_logger()

FORGOT_URL = "https://the-internet.herokuapp.com/forgot_password"


def test_forgot_password(driver):
    logger.info("Forgot Password test started")

    page = ForgotPasswordPage(driver)
    page.open(FORGOT_URL)

    page.reset_password("abc@gmail.com")

    result_text = page.get_result_text()
    logger.info(f"Forgot password page result: {result_text}")

    # ✅ Expected result on Herokuapp after clicking Retrieve password
    assert result_text.strip() == "Internal Server Error"


