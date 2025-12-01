from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class AccountCreatedPage(BasePage):

    ACCOUNT_CREATED_MSG = (By.CSS_SELECTOR, "[data-qa='account-created']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def is_account_created(self) -> bool:
        return self.is_visible(self.ACCOUNT_CREATED_MSG)

    def click_continue(self):
        self.safe_click(self.CONTINUE_BUTTON)
