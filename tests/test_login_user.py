class TestLoginUser:
    def test_login_user_success(self, login_user_api, create_user_api, delete_user, random_user_payload_for_create):
        create_user_api.create_user(random_user_payload_for_create)
        response = login_user_api.login_user(random_user_payload_for_create)

        assert response.status_code == 200
        assert response.json()['user']['email'] == random_user_payload_for_create['email']
        assert response.json()['user']['name'] == random_user_payload_for_create['name']
        delete_user(response.json()['accessToken'])

    def test_login_user_incorrect_password_error(self, login_user_api, create_user_api, random_user_payload_for_create, login_delete_user):
        create_user_api.create_user(random_user_payload_for_create)
        response = login_user_api.login_user(payload={
            'email': random_user_payload_for_create['email'],
            'password': 'ohoho123666'
        })

        assert response.status_code == 401
        assert response.json() == {'success': False, 'message': 'email or password are incorrect'}

        login_delete_user(random_user_payload_for_create)
