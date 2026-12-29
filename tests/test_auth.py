def test_register_user_success(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "testuser1111",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "testuser@example.com"
    assert "id" in data


def test_register_duplicate_username_fails(client):
    # ثبت‌نام اولیه
    client.post(
        "/auth/register",
        json={
            "username": "duplicate_user",
            "email": "user1@example.com",
            "password": "duplicate_user1111",
        },
    )

    # تلاش مجدد با همان یوزرنیم
    response = client.post(
        "/auth/register",
        json={
            "username": "duplicate_user",
            "email": "user2@example.com",
            "password": "duplicate_user1111",
        },
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Username already registered"


def test_login_success(client):
    # ابتدا ثبت‌نام کاربر
    client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "loginuser@example.com",
            "password": "loginuser1111",
        },
    )

    # تست ورود (Login با فرم دیتا ارسال می‌شود)
    response = client.post(
        "/auth/login",
        data={
            "username": "loginuser",
            "password": "loginuser1111",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
