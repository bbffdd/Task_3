import allure
import requests

from data import API_URL


def _auth_headers(token):
    return {"Authorization": token} if token else {}


def register_user(payload):
    with allure.step("Зарегистрировать пользователя через API"):
        return requests.post(f"{API_URL}/auth/register", json=payload, timeout=60)


@allure.step("Получить ингредиенты через API")
def get_ingredients():
    return requests.get(f"{API_URL}/ingredients", timeout=60)


@allure.step("Получить ленту заказов через API")
def get_feed(timeout=60):
    return requests.get(f"{API_URL}/orders/all", timeout=timeout)


def get_order(number, timeout=60):
    with allure.step("Получить заказ через API"):
        return requests.get(f"{API_URL}/orders/{number}", timeout=timeout)


def create_order(payload, token):
    with allure.step("Создать заказ через API"):
        return requests.post(
            f"{API_URL}/orders",
            json=payload,
            headers=_auth_headers(token),
            timeout=60,
        )


def delete_user(token):
    with allure.step("Удалить тестового пользователя через API"):
        return requests.delete(
            f"{API_URL}/auth/user",
            headers=_auth_headers(token),
            timeout=60,
        )
