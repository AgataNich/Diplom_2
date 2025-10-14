import pytest
import requests
from generators import random_email, random_name, password_generator
from urls import Url


# Создание нового пользователя
@pytest.fixture
def new_user_data():
    return {
        "email": random_email(),
        "password": password_generator(),
        "name": random_name()
    }

# Создаёт существующего пользователя перед тестами логина.
@pytest.fixture
def create_user(new_user_data):

    # Регистрация пользователя
    response = requests.post(Url.create_user, json=new_user_data)

    # Если пользователь уже существует, пробуем с новым email
    if response.status_code == 403:
        new_user_data["email"] = random_email()
        requests.post(Url.create_user, json=new_user_data)

    return new_user_data

# Создание пользователя и возвращение accessToken
@pytest.fixture
def auth_token():
    user_data = {
        "email": random_email(),
        "password": str(password_generator()),
        "name": random_name()
    }

    # Регистрируем нового пользователя
    response = requests.post(Url.create_user, json=user_data)
    assert response.status_code in (200, 201), f"User creation failed: {response.text}"

    token = response.json().get("accessToken")
    assert token, f"Token not received: {response.text}"
    return token