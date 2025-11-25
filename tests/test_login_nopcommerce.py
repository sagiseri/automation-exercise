import os
import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("email,password,expected_error", [
    ("wrong@example.com", "wrongpass", "Login was unsuccessful"),
])
def test_login_invalid(browser, email, password, expected_error):
    base_url = os.getenv("BASE_URL", "https://demo.nopcommerce.com")
    login_page = LoginPage(browser)
    login_page.open(base_url)
    login_page.login(email, password)

    # בדיקה שהודעת שגיאה מופיעה
    error = login_page.get_error_message()
    assert expected_error in error
