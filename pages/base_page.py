from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def select_dropdown(self, locator: tuple, value: str):
        """בחר ערך מתפריט נפתח"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        Select(element).select_by_visible_text(value)

    def is_visible(self, locator: tuple) -> bool:
        """בדוק אם אלמנט נראה"""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
