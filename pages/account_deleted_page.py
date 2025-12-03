from selenium.webdriver.common.by import By
from .base_page import BasePage

class AccountDeletedPage(BasePage):
    PAGE_IDENTIFIER = (By.CSS_SELECTOR, "[data-qa='account-deleted']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def click_continue(self):
        self.safe_click(self.CONTINUE_BUTTON)
