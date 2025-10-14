import pytest
import requests
import allure
from urls import Url
from data import UserData, ResponseMessages


@allure.epic("API Tests")
class TestCreateUser:

    @allure.title("Успешная регистрация нового пользователя")
    def test_register_new_user(self, new_user_data):
        with allure.step("Отправляем POST запрос на регистрацию нового пользователя"):
            response = requests.post(Url.create_user, json=new_user_data)

        with allure.step("Проверяем, что код ответа 200"):
            assert response.status_code == 200, f"Unexpected status code: {response.status_code}"

        with allure.step("Проверяем содержание ответа"):
            data = response.json()
            assert data["success"] is True
            assert data["user"]["email"] == new_user_data["email"]
            assert "accessToken" in data
            assert "refreshToken" in data


    @allure.title("Регистрация уже существующего пользователя")
    def test_register_existing_user(self, new_user_data):
        with allure.step("Сначала создаём пользователя (если ещё нет)"):
            requests.post(Url.create_user, json=new_user_data)

        with allure.step("Пробуем зарегистрировать пользователя снова"):
            response = requests.post(Url.create_user, json=new_user_data)

        with allure.step("Проверяем, что код ответа 403 и сообщение об ошибке"):
            assert response.status_code == 403
            data = response.json()
            assert data["success"] is False
            assert data["message"] == ResponseMessages.REGISTER_EXISTS


    @allure.title("Регистрация без обязательных полей")
    @pytest.mark.parametrize("payload, missing_field", UserData.INVALID_REGISTER_CASES)
    def test_register_missing_fields(self, payload, missing_field):
        with allure.step(f"Отправляем POST запрос без поля '{missing_field}'"):
            response = requests.post(Url.create_user, json=payload)

        with allure.step("Проверяем, что код ответа 403 и сообщение об ошибке"):
            assert response.status_code == 403
            data = response.json()
            assert data["success"] is False
            assert data["message"] == ResponseMessages.REGISTER_MISSING_FIELDS