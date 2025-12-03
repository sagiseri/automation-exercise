from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):

    # ---------- General Elements ----------
    PAGE_IDENTIFIER = (By.CSS_SELECTOR, "a[href='/' i][style*='color: orange']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[href='/login']")

    # ---------- Logged-in User Elements ----------
    LOGGED_IN_LABEL = (By.XPATH, "//a[contains(text(),'Logged in as')]")
    DELETE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "[href='/delete_account']")
    ACCOUNT_DELETED_MSG = (By.CSS_SELECTOR, "[data-qa='account-deleted']")

    # ---------- Actions for Non-Logged Users ----------
    def go_to_login(self):
        self.safe_click(self.LOGIN_BUTTON)
    # ---------- Actions for Logged-In Users ----------
    def is_user_logged_in(self) -> bool:
        """Returns True if the 'Logged in as' label is visible, otherwise False."""
        return self.is_visible(self.LOGGED_IN_LABEL)

    def delete_account(self):
        self.safe_click(self.DELETE_ACCOUNT_BUTTON)
