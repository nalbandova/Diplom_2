import pytest

import helpers


@pytest.fixture
def user_data():
    return helpers.generate_user_data()



@pytest.fixture
def cleanup_user(user_data):
    """После теста удаляет пользователя с данными user_data, если он был создан."""
    yield
    response = helpers.login_user({"email": user_data["email"], "password": user_data["password"]})
    token = response.json().get("accessToken")
    if token:
        helpers.delete_user(token)


@pytest.fixture
def registered_user(user_data, cleanup_user):
    """Готовит пользователя для тестов, где регистрация не является проверяемым шагом."""
    return helpers.register_user(user_data)


@pytest.fixture
def access_token(registered_user):
    return registered_user.json()["accessToken"]


@pytest.fixture
def ingredient_ids():
    ingredients = helpers.get_ingredients().json()["data"]
    return [ingredients[0]["_id"], ingredients[1]["_id"]]
