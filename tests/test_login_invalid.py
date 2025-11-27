from config.config import BASE_URL
import pytest
from pages.auth_page import AuthPage

@pytest.mark.parametrize("email,password,expected_error", [
    ("wrong@example.com", "wrongpass", "Your email or password is incorrect!"),
])
def test_login_invalid(browser, email, password, expected_error):
    login_page = AuthPage(browser)
    login_page.open(BASE_URL)
    login_page.login(email, password)

    error = login_page.get_login_error()
    assert expected_error in error
