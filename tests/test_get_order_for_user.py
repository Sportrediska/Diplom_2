class TestGetOrderUser:
    def test_get_order_user_authorized_success(self, user_token, delete_user, get_order_user):
        response = get_order_user.get_order_user(user_token)

        assert response.status_code == 200
        assert response.json()['success'] == True

        delete_user(user_token)

    def test_get_order_user_unauthorized_error(self, user_token, delete_user, get_order_user):
        response = get_order_user.get_order_user()

        assert response.status_code == 401
        assert response.json()['success'] == False

        delete_user(user_token)
