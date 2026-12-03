import pytest
from helpers.api_client import StellarBurgersApi
from helpers.config import BASE_URL
from helpers.data_generator import generate_random_email, generate_random_password
from helpers.webdriver_factory import WebdriverFactory


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser_name = request.param
    browser = WebdriverFactory.get_webdriver(browser_name)
    browser.maximize_window()
    browser.get(BASE_URL)
    yield browser
    browser.quit()


@pytest.fixture
def user_data():
    return {
        "email": generate_random_email(),
        "password": generate_random_password(),
        "name": "Test User"
    }


@pytest.fixture
def registered_user(user_data):
    response = StellarBurgersApi.register_user(
        user_data["email"], user_data["password"], user_data["name"]
    )
    response.raise_for_status()
    data = response.json()

    yield {
        **user_data,
        "accessToken": data["accessToken"],
        "refreshToken": data["refreshToken"]
    }

    StellarBurgersApi.delete_user(data["accessToken"])
