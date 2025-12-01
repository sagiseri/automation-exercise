from selenium.webdriver.common.by import By
from .base_page import BasePage

class AccountDeletedPage(BasePage):

    ACCOUNT_DELETED_MSG = (By.CSS_SELECTOR, "[data-qa='account-deleted']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def is_account_deleted(self) -> bool:
        return self.is_visible(self.ACCOUNT_DELETED_MSG)

    def click_continue(self):
        self.safe_click(self.CONTINUE_BUTTON)
