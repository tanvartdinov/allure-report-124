# pip install pytest-html
# python -m pytest -v --tb=short --html=report.html
# pip install allure-pytest
# pip install allure-python-commons
# python -m pytest -v --tb=short --alluredir=allure-results
# allure serve allure-results

import requests
import allure

from utils.api_client import APIClient
from utils.helpers import assert_response_statuscode


@allure.epic('Авторизация')
@allure.feature('Авторизация через /login')
@allure.title('Успешная авторизация с валидным паролем')
@allure.description('Успешная авторизация через /login')
def test_login_success(valid_credentials):
    client = APIClient()
    login, password = valid_credentials
    response = client.login(login, password)
    assert_response_statuscode(response, 200)

@allure.epic('Авторизация')
@allure.feature('Авторизация через /login')
@allure.title('Неуспешная авторизация с невалидным паролем')
@allure.description('Неуспешная авторизация через /login')
def test_login_failed_invalid_password(invalid_credentials):
    client = APIClient()
    login, password = invalid_credentials
    response = client.login(login, password)
    assert_response_statuscode(response, 403)

@allure.epic('Авторизация')
@allure.feature('Авторизация через /v2/login')
@allure.title('Успешная авторизация с валидным паролем')
@allure.description('Успешная авторизация через /v2/login')
def test_login_v2_success(valid_credentials):
    client = APIClient()
    login, password = valid_credentials
    response = client.login_v2(login, password)
    assert_response_statuscode(response, 200)

@allure.epic('Авторизация')
@allure.feature('Авторизация через /v2/login')
@allure.title('Неуспешная авторизация с невалидным паролем')
@allure.description('Неуспешная авторизация через /v2/login')
def test_login_v2_failed_invalid_password(invalid_credentials):
    client = APIClient()
    login, password = invalid_credentials
    response = client.login_v2(login, password)
    assert_response_statuscode(response, 403)