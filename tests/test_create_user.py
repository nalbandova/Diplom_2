import allure
import pytest

import helpers


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_data, cleanup_user):
        response = helpers.register_user(user_data)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_existing_user(self, user_data, cleanup_user):
        helpers.register_user(user_data)
        response = helpers.register_user(user_data)
        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без поля {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, user_data, missing_field):
        user_data.pop(missing_field)
        response = helpers.register_user(user_data)
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"
        