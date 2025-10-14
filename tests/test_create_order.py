import pytest
import requests
import allure
from urls import Url
from data import OrderData, ResponseMessages


@allure.epic("API Tests")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, auth_token):
        with allure.step("Отправляем POST запрос на создание заказа с токеном"):
            headers = {"Authorization": auth_token}
            payload = {"ingredients": OrderData.VALID_INGREDIENTS}

        with allure.step("Отправляем POST запрос с токеном и валидными ингредиентами"):
            response = requests.post(Url.create_order, headers=headers, json=payload)

        with allure.step("Проверяем, что код ответа 200 и заказ создан"):
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
            assert "order" in data
            assert "number" in data["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        with allure.step("Отправляем POST запрос без токена"):
            payload = {"ingredients": OrderData.VALID_INGREDIENTS}
            response = requests.post(Url.create_order, json=payload)

        with allure.step("Проверяем, что заказ нельзя создать (сервер не допускает без авторизации)"):
            assert response.status_code == 403

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, auth_token):
        with allure.step("Отправляем POST запрос без списка ингредиентов"):
            headers = {"Authorization": auth_token}
            payload = {"ingredients": OrderData.EMPTY_INGREDIENTS}
            response = requests.post(Url.create_order, headers=headers, json=payload)

        with allure.step("Проверяем код 400 и сообщение об ошибке"):
            assert response.status_code == 400
            data = response.json()
            assert data["success"] is False
            assert data["message"] == ResponseMessages.MISSING_INGREDIENTS

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredients(self, auth_token):
        with allure.step("Отправляем POST запрос с невалидным ингредиентом"):
            headers = {"Authorization": auth_token}
            payload = {"ingredients": OrderData.INVALID_INGREDIENTS}
            response = requests.post(Url.create_order, headers=headers, json=payload)

        with allure.step("Проверяем код 500 Internal Server Error"):
            assert response.status_code == 500