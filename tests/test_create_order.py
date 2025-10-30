class TestCreateOrder:
    def test_create_order_authorized_user_success(self, create_user_api, login_user_api, create_order_api, random_user_payload_for_create,
                                                  random_ingredient_ids, delete_user):
        create_user_api.create_user(random_user_payload_for_create)
        response_login = login_user_api.login_user(random_user_payload_for_create)
        token = response_login.json()['accessToken'].replace('Bearer ', '')
        response = create_order_api.create_order(random_ingredient_ids, token)

        assert response.status_code == 200
        assert response.json()['success'] == True

        delete_user(token)

    def test_create_order_unauthorized_user_error(self, create_user_api, create_order_api, random_ingredient_ids):
        response = create_order_api.create_order(random_ingredient_ids)

        assert response.status_code == 401

    def test_create_order_no_ingredients_error(self, create_user_api, login_user_api, create_order_api, random_user_payload_for_create,
                                               delete_user):
        create_user_api.create_user(random_user_payload_for_create)
        response_login = login_user_api.login_user(random_user_payload_for_create)
        token = response_login.json()['accessToken'].replace('Bearer ', '')
        response = create_order_api.create_order(token=token)

        assert response.status_code == 400
        assert response.json() == {'success': False, 'message': 'Ingredient ids must be provided'}

        delete_user(token)

    def test_create_order_incorrect_hash_error(self, create_user_api, login_user_api, create_order_api, random_user_payload_for_create, delete_user):
        create_user_api.create_user(random_user_payload_for_create)
        response_login = login_user_api.login_user(random_user_payload_for_create)
        token = response_login.json()['accessToken'].replace('Bearer ', '')
        response = create_order_api.create_order({
            "ingredients": ["no_existing_ingredient"]
        }, token)

        assert response.status_code == 500

        delete_user(token)
