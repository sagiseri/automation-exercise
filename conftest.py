import os
import pytest
from utils.driver_factory import create_driver
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="session")
def browser():
    headless = os.getenv("HEADLESS", "true").lower() == "true"
    driver = create_driver(headless=headless)
    yield driver
    driver.quit()
