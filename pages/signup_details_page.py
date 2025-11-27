from selenium.webdriver.common.by import By
from .base_page import BasePage

class SignupDetailsPage(BasePage):

    # ---------- TITLE / GENDER ----------
    TITLE_MR = (By.ID, "id_gender1")
    TITLE_MRS = (By.ID, "id_gender2")

    # ---------- ACCOUNT INFO ----------
    PASSWORD_INPUT_ACCOUNT = (By.ID, "password")
    DOB_DAY = (By.ID, "days")
    DOB_MONTH = (By.ID, "months")
    DOB_YEAR = (By.ID, "years")
    NEWSLETTER_CHECKBOX = (By.ID, "newsletter")
    OFFERS_CHECKBOX = (By.ID, "optin")

    # ---------- ADDRESS INFO ----------
    FIRST_NAME_INPUT = (By.ID, "first_name")
    LAST_NAME_INPUT = (By.ID, "last_name")
    COMPANY_INPUT = (By.ID, "company")
    ADDRESS1_INPUT = (By.ID, "address1")
    ADDRESS2_INPUT = (By.ID, "address2")
    COUNTRY_SELECT = (By.ID, "country")
    STATE_INPUT = (By.ID, "state")
    CITY_INPUT = (By.ID, "city")
    ZIPCODE_INPUT = (By.ID, "zipcode")
    MOBILE_INPUT = (By.ID, "mobile_number")

    # ---------- BUTTONS ----------
    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "[data-qa='create-account']")
    ACCOUNT_CREATED_MSG = (By.CSS_SELECTOR, "[data-qa='account-created']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")
    DELETE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "[data-qa='delete-account']")
    ACCOUNT_DELETED_MSG = (By.CSS_SELECTOR, "[data-qa='account-deleted']")

    # ---------------- METHODS ----------------
    def select_title(self, title: str = "mr"):
        title = title.lower()
        if title == "mr":
            self.click(self.TITLE_MR)
        elif title == "mrs":
            self.click(self.TITLE_MRS)
        else:
            raise ValueError("title must be 'mr' or 'mrs'")

    def fill_account_information(
        self,
        title: str,
        password: str,
        newsletter: bool = True,
        offers: bool = True,
        first_name: str = "",
        last_name: str = "",
        company: str = "",
        address1: str = "",
        address2: str = "",
        country: str = "",
        state: str = "",
        city: str = "",
        zipcode: str = "",
        mobile_number: str = "",
        dob: tuple = (1, "January", 2000)
    ):
        # Title
        self.select_title(title)

        # Account info
        self.type(self.PASSWORD_INPUT_ACCOUNT, password)
        self.select_dropdown(self.DOB_DAY, str(dob[0]))
        self.select_dropdown(self.DOB_MONTH, str(dob[1]))
        self.select_dropdown(self.DOB_YEAR, str(dob[2]))

        if newsletter:
            self.click(self.NEWSLETTER_CHECKBOX)
        if offers:
            self.click(self.OFFERS_CHECKBOX)

        # Address information
        self.type(self.FIRST_NAME_INPUT, first_name)
        self.type(self.LAST_NAME_INPUT, last_name)
        self.type(self.COMPANY_INPUT, company)
        self.type(self.ADDRESS1_INPUT, address1)
        self.type(self.ADDRESS2_INPUT, address2)
        self.select_dropdown(self.COUNTRY_SELECT, country)
        self.type(self.STATE_INPUT, state)
        self.type(self.CITY_INPUT, city)
        self.type(self.ZIPCODE_INPUT, zipcode)
        self.type(self.MOBILE_INPUT, mobile_number)

    def create_account(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)
