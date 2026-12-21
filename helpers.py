import uuid

from data import TEST_PASSWORD


def generate_user_data():
    # Уникальный адрес электронной почты нужен для независимого создания тестового пользователя.
    return {
        "email": f"ivan.petrov.{uuid.uuid4().hex[:10]}@yandex.ru",
        "password": TEST_PASSWORD,
        "name": "Иван Петров",
    }
