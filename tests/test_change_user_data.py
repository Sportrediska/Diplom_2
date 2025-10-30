class TestChangeUserData:
    def test_change_user_data_authorized_all_fields_success(self, create_user_api, login_user_api, random_user_payload_for_create, delete_user,
                                                            change_user_data_api):
        create_user_api.create_user(random_user_payload_for_create)
        response = login_user_api.login_user(random_user_payload_for_create)
        token = response.json()['accessToken'].replace('Bearer ', '')
        payload = {
            'email': '123' + random_user_payload_for_create['email'],
            'password': 'qwe' + random_user_payload_for_create['password'],
            'name': 'ty' + random_user_payload_for_create['name']
        }
        response = change_user_data_api.change_user_data(payload, token)

        assert response.status_code == 200
        assert response.json()['user']['email'] == payload['email']
        assert response.json()['user']['name'] == payload['name']

        response = login_user_api.login_user(payload)

        assert response.status_code == 200

        delete_user(response.json()['accessToken'])

    def test_change_user_data_unauthorized_all_fields_error(self, random_user_payload_for_create, change_user_data_api):
        payload = {
            'email': '61y' + random_user_payload_for_create['email'],
            'password': 'tes' + random_user_payload_for_create['password'],
            'name': 'tik' + random_user_payload_for_create['name']
        }
        response = change_user_data_api.change_user_data(payload)

        assert response.status_code == 401
        assert response.json() == {'success': False, 'message': 'You should be authorised'}
