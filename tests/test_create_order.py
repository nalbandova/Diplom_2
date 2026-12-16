import allure

import helpers


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Заказ с авторизацией и ингредиентами")
    def test_create_order_with_auth(self, access_token, ingredient_ids):
        response = helpers.create_order(ingredient_ids, token=access_token)
        assert response.status_code == 200
        assert "number" in response.json()["order"]

    @allure.title("Заказ без авторизации")
    def test_create_order_without_auth(self, ingredient_ids):
        response = helpers.create_order(ingredient_ids)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Заказ без ингредиентов")
    def test_create_order_without_ingredients(self, access_token):
        response = helpers.create_order([], token=access_token)
        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_hash(self, access_token):
        response = helpers.create_order(["invalid_hash_000"], token=access_token)
        assert response.status_code == 500
        