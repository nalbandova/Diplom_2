import random
import string

import allure
import requests

import config


def _random_string(length=10):
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))


def generate_user_data():
    return {
        "email": f"{_random_string()}@example.com",
        "password": _random_string(12),
        "name": _random_string(8),
    }


@allure.step("Регистрация пользователя")
def register_user(user_data):
    return requests.post(config.REGISTER_URL, json=user_data)


@allure.step("Авторизация пользователя")
def login_user(credentials):
    return requests.post(config.LOGIN_URL, json=credentials)


@allure.step("Удаление пользователя")
def delete_user(token):
    return requests.delete(config.USER_URL, headers={"Authorization": token})


@allure.step("Получение списка ингредиентов")
def get_ingredients():
    return requests.get(config.INGREDIENTS_URL)


@allure.step("Создание заказа")
def create_order(ingredients, token=None):
    headers = {"Authorization": token} if token else {}
    return requests.post(config.ORDERS_URL, json={"ingredients": ingredients}, headers=headers)
