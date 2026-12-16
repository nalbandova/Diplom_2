import pytest

import helpers


@pytest.fixture
def user_data():
    return helpers.generate_user_data()


@pytest.fixture
def register_response(user_data):
    """Регистрирует нового пользователя, после теста удаляет его."""
    response = helpers.register_user(user_data)
    yield response
    token = response.json().get("accessToken")
    if token:
        helpers.delete_user(token)


@pytest.fixture
def access_token(register_response):
    return register_response.json()["accessToken"]


@pytest.fixture
def ingredient_ids():
    ingredients = helpers.get_ingredients().json()["data"]
    return [ingredients[0]["_id"], ingredients[1]["_id"]]
