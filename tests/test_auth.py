def test_signup_success(client, test_user_data):
    response = client.post("/api/v1/auth/signup", json=test_user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == test_user_data["email"]
    assert data["username"] == test_user_data["username"]
    assert "password" not in data
    assert "id" in data


def test_signup_duplicate_email(client, test_user_data):
    client.post("/api/v1/auth/signup", json=test_user_data)
    response = client.post("/api/v1/auth/signup", json=test_user_data)
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_signup_duplicate_username(client, test_user_data):
    client.post("/api/v1/auth/signup", json=test_user_data)
    duplicate_data = {**test_user_data, "email": "other@example.com"}
    response = client.post("/api/v1/auth/signup", json=duplicate_data)
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_login_success(client, create_test_user):
    login_data = {
        "username": create_test_user["user_data"]["email"],
        "password": create_test_user["user_data"]["password"],
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client, create_test_user):
    login_data = {
        "username": create_test_user["user_data"]["email"],
        "password": "WrongPassword123!",
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 401


def test_login_wrong_email(client, create_test_user):
    login_data = {"username": "nonexistent@example.com", "password": "TestPass123!"}
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 401
