from selenium.webdriver.common.by import By
from .base_page import BasePage

class RegisterPage(BasePage):

    # לוקטורים
    FIRST_NAME = (By.ID, "FirstName")
    LAST_NAME = (By.ID, "LastName")
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    CONFIRM_PASSWORD = (By.ID, "ConfirmPassword")
    REGISTER_BUTTON = (By.ID, "register-button")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "result")

    # Gender
    GENDER_MALE = (By.ID, "gender-male")
    GENDER_FEMALE = (By.ID, "gender-female")

    def open(self, base_url):
        self.driver.get(f"{base_url}/register")

    def select_gender(self, gender="male"):
        if gender.lower() == "male":
            self.click(self.GENDER_MALE)
        else:
            self.click(self.GENDER_FEMALE)

    def fill_form(self, first, last, email, password):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.type(self.CONFIRM_PASSWORD, password)

    def submit(self):
        self.click(self.REGISTER_BUTTON)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)
