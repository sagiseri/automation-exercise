from selenium.webdriver.common.by import By
from .base_page import BasePage

class AuthPage(BasePage):

    # Login locators
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-qa='login-email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-qa='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "form p[style*='color: red']")
    PAGE_IDENTIFIER = EMAIL_INPUT

    # Signup locators
    SIGNUP_NAME_INPUT = (By.CSS_SELECTOR, "[data-qa='signup-name']")
    SIGNUP_EMAIL_INPUT = (By.CSS_SELECTOR, "[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "[data-qa='signup-button']")

    def open(self, base_url):
        self.driver.get(f"{base_url}/login")

    # ---------------- LOGIN ----------------
    def login(self, email, password):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.safe_click(self.LOGIN_BUTTON)

    def is_login_error_visible(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE)

    def get_login_error_text(self):
        return self.get_text(self.ERROR_MESSAGE)

    # ---------------- SIGNUP ----------------
    def signup_initial(self, name, email):
        self.type(self.SIGNUP_NAME_INPUT, name)
        self.type(self.SIGNUP_EMAIL_INPUT, email)
        self.safe_click(self.SIGNUP_BUTTON)
