from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class AccountCreatedPage(BasePage):
    PAGE_IDENTIFIER = (By.CSS_SELECTOR, "[data-qa='account-created']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def click_continue(self):
        self.safe_click(self.CONTINUE_BUTTON)


