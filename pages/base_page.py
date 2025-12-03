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
        element = self.wait.until(EC.visibility_of_element_located(locator))
        Select(element).select_by_visible_text(value)

    def is_visible(self, locator: tuple) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    def scroll_into_view(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def safe_click(self, locator):
        element = self.scroll_into_view(locator)
        self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def wait_for_element(self, locator: tuple):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_loaded(self) -> bool:
        return self.is_visible(self.PAGE_IDENTIFIER)
