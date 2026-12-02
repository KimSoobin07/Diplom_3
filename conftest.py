import pytest
import requests
from faker import Faker
from selenium import webdriver
from urls import Urls

fake = Faker()


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture
def registered_user():
    user_data = {
        "email": fake.unique.email(),
        "password": fake.password(length=10),
        "name": fake.first_name()
    }
    response = requests.post(Urls.API_REGISTER, json=user_data)
    token = response.json().get("accessToken")
    yield user_data
    if token:
        requests.delete(Urls.API_USER, headers={"Authorization": token})
