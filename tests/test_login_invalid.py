from config.config import BASE_URL
import pytest
from pages.auth_page import AuthPage

@pytest.mark.parametrize("email,password,expected_error", [
    ("wrong@example.com", "wrongpass", "Your email or password is incorrect!"),
])
def test_login_invalid(browser, email, password, expected_error):
    login_page = AuthPage(browser)
    login_page.open(BASE_URL)

    assert login_page.is_loaded(), "Login page did not load"

    login_page.login(email, password)

    assert login_page.is_login_error_visible(), "Login error message not displayed"
    error_text = login_page.get_login_error_text()
    assert expected_error in error_text, f"Expected error '{expected_error}' but got '{error_text}'"
