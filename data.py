class UserData:

    # Некорректные комбинации для авторизации
    INVALID_LOGIN_CASES = [
        (
            {"email": "wrong_user@yandex.ru", "password": "wrong_password"},
            "Оба поля неверные"
        ),
        (
            {"email": "wrong_email@yandex.ru", "password": "password123"},
            "Неверный email, правильный пароль"
        ),
        (
            {"email": "existing_user@yandex.ru", "password": "wrong_password"},
            "Правильный email, неверный пароль"
        )
    ]

    # Некорректные запросы для регистрации (нет обязательных полей)
    INVALID_REGISTER_CASES = [
        ({"password": "password123", "name": "NoEmail"}, "email"),
        ({"email": "no_password@yandex.ru", "name": "NoPassword"}, "password"),
        ({"email": "no_name@yandex.ru", "password": "password123"}, "name"),
    ]

class OrderData:

    # Валидные ингредиенты (из актуальных заказов)
    VALID_INGREDIENTS = [
        "61c0c5a71d1f82001bdaaa72",  # булка
        "61c0c5a71d1f82001bdaaa71",  # соус/мясо
        "61c0c5a71d1f82001bdaaa6c"  # начинка
    ]

    # Не переданы ингредиенты
    EMPTY_INGREDIENTS = []

    # Невалидные ингредиенты (чтобы вызвать ошибку 500)
    INVALID_INGREDIENTS = ["111111111111111111111111"]

class ResponseMessages:
    REGISTER_EXISTS = "User already exists"
    REGISTER_MISSING_FIELDS = "Email, password and name are required fields"
    INVALID_LOGIN = "email or password are incorrect"
    MISSING_INGREDIENTS = "Ingredient ids must be provided"