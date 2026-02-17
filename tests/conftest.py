import allure
import pytest


@pytest.fixture
@allure.step('Подготовка валидных тестовых данных')
@allure.title('Тестовые данные')
def valid_credentials():
    return 'testatr0207251', '123456'

@pytest.fixture
@allure.step('Подготовка невалидных тестовых данных')
@allure.title('Тестовые данные')
def invalid_credentials():
    return 'testatr0207251', '1234'