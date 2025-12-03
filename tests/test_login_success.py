
from config.config import BASE_URL
from pages.auth_page import AuthPage
from pages.home_page import HomePage


def test_login_success(browser, valid_user):
    login_page = AuthPage(browser)
    login_page.open(BASE_URL)

    assert login_page.is_loaded(), "Login page did not load!"

    login_page.login(valid_user["email"], valid_user["password"])

    home_page = HomePage(browser)
    assert home_page.is_loaded(), "Home page did not load after login!"
    assert home_page.is_user_logged_in(), "User not logged in"
