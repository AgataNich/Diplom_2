from faker import Faker
import random
import string

fake = Faker()


def random_email():
    return f"{''.join(random.choices(string.ascii_lowercase + string.digits, k=8))}@yandex.ru"


def random_name():
    return ''.join(random.choices(string.ascii_letters, k=6))


def password_generator():
    return str(fake.random_number(digits=5))

