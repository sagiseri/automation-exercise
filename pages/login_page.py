from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):

    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button.button-1.login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.message-error")

    def open(self, base_url):
        self.driver.get(f"{base_url}/login")

    def login(self, email, password):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
