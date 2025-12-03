from pages.home_page import  HomePage
from pages.account_created_page import AccountCreatedPage
from pages.account_deleted_page import AccountDeletedPage
from pages.signup_details_page import SignupDetailsPage
from pages.auth_page import AuthPage
from config.config import BASE_URL


def test_register_and_delete_user(browser, user_data):
    # ---------------- Signup initial ----------------
    auth_page = AuthPage(browser)
    auth_page.open(BASE_URL)
    assert auth_page.is_loaded(), "Auth page did not load!"
    auth_page.signup_initial(user_data["name"], user_data["email"])

    # ---------------- Fill account information ----------------
    signup_page = SignupDetailsPage(browser)
    assert signup_page.is_loaded(), "Signup details page did not load!"
    signup_page.fill_account_information(
        title="mr",
        password=user_data["password"],
        newsletter=True,
        offers=True,
        first_name=user_data["name"],
        last_name="Test",
        company="TestCompany",
        address1="123 Test St",
        address2="Suite 1",
        country="United States",
        state="TestState",
        city="TestCity",
        zipcode="12345",
        mobile_number="1234567890"
    )


    signup_page.create_account()

    # ---------------- Account Created Page ----------------
    created_page = AccountCreatedPage(browser)
    assert created_page.is_loaded(), "Account Created page did not load!"
    created_page.click_continue()

    # ---------------- Home Page ----------------
    home_page = HomePage(browser)
    assert home_page.is_loaded(), "Home page did not load after account creation!"
    assert home_page.is_user_logged_in(), "User not logged in"

    # ---------------- Delete Account ----------------
    home_page.delete_account()

    # ---------------- Account Deleted Page ----------------
    deleted_page = AccountDeletedPage(browser)
    assert deleted_page.is_loaded(), "Account Deleted page did not load!"

    deleted_page.click_continue()
