class TestCreateUser:
    def test_create_user_success(self, create_user_api, random_user_payload_for_create, login_delete_user):
        response = create_user_api.create_user(random_user_payload_for_create)
        assert response.status_code == 200
        assert response.json()['user']['email'] == random_user_payload_for_create['email']
        assert response.json()['user']['name'] == random_user_payload_for_create['name']
        login_delete_user(random_user_payload_for_create)

    def test_create_user_duplicate_error(self, create_user_api, random_user_payload_for_create, login_delete_user):
        create_user_api.create_user(random_user_payload_for_create)
        response = create_user_api.create_user(random_user_payload_for_create)
        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': 'User already exists'}
        login_delete_user(random_user_payload_for_create)

    def test_create_user_no_required_field_error(self, create_user_api, random_user_payload_for_create):
        response = create_user_api.create_user(payload={
            "email": random_user_payload_for_create['email'],
            "name": random_user_payload_for_create['name']
        })
        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': 'Email, password and name are required fields'}
