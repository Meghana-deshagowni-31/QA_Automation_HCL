from selenium.webdriver.common.by import By


class ForgotPasswordPage:
    def __init__(self, driver):
        self.driver = driver

    EMAIL_INPUT = (By.ID, "email")
    RETRIEVE_BUTTON = (By.ID, "form_submit")
    RESULT_TEXT = (By.TAG_NAME, "h1")  # Herokuapp shows "Internal Server Error" in <h1>

    def open(self, url):
        self.driver.get(url)

    def reset_password(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        self.driver.find_element(*self.RETRIEVE_BUTTON).click()

    def get_result_text(self):
        return self.driver.find_element(*self.RESULT_TEXT).text.strip()
