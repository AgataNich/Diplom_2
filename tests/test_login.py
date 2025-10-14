import pytest
import requests
import allure
from urls import Url
from data import UserData, ResponseMessages

@allure.epic("API Tests Login")
class TestLogin:
    @allure.title("Успешный вход существующего пользователя")
    def test_login_existing_user(self, create_user):
        login_data = {
            "email": create_user["email"],
            "password": create_user["password"]
        }

        with allure.step("Отправляем POST запрос на логин существующего пользователя"):
            response = requests.post(Url.user_login, json=login_data)

        with allure.step("Проверяем, что код ответа 200"):
            assert response.status_code == 200

        with allure.step("Проверяем содержимое ответа"):
            data = response.json()
            assert data["success"] is True
            assert data["user"]["email"] == login_data["email"]
            assert "accessToken" in data
            assert "refreshToken" in data

    @allure.title("Невозможный вход с неправильными учетными данными")
    @pytest.mark.parametrize("payload, description", UserData.INVALID_LOGIN_CASES)
    def test_login_invalid_user(self, payload, description):
        with allure.step(f"Отправляем POST запрос ({description})"):
            response = requests.post(Url.user_login, json=payload)

        with allure.step("Проверяем код ответа 401"):
            assert response.status_code == 401, f"Unexpected status: {response.status_code}"

        with allure.step("Проверяем сообщение об ошибке"):
            data = response.json()
            assert data["success"] is False
            assert data["message"] == ResponseMessages.INVALID_LOGIN