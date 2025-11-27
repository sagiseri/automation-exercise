import pytest
from config.config import  HEADLESS, DEFAULT_EMAIL, DEFAULT_PASSWORD
from utils.driver_factory import create_driver
from utils.faker_utils import random_name, random_email, random_password

# -------------------------------
# FIXTURES PYTEST
# -------------------------------

@pytest.fixture(scope="session")
def browser():

    driver = create_driver(headless=HEADLESS)
    yield driver
    driver.quit()


@pytest.fixture
def user_data():
    return {
        "name": random_name(),
        "email": random_email(),
        "password": random_password()
    }


@pytest.fixture
def default_user():
    return {
        "email": DEFAULT_EMAIL,
        "password": DEFAULT_PASSWORD
    }
