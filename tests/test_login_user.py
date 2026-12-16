import allure

import helpers


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, register_response, user_data):
        response = helpers.login_user({"email": user_data["email"], "password": user_data["password"]})
        assert response.status_code == 200
        assert "accessToken" in response.json()

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_wrong_credentials(self, user_data):
        response = helpers.login_user({"email": user_data["email"], "password": user_data["password"]})
        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"
        