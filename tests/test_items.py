def test_create_item_unauthorized(client):
    response = client.post(
        "/items/",
        json={"name": "laptop", "price": 1200.0, "category_id": 1},
    )
    assert response.status_code == 401


def test_create_item_authorized(authorized_client):
    cat_res = authorized_client.post(
        "/categories/",
        json={"name": "Electronics"},
    )
    cat_id = cat_res.json()["id"]

    response = authorized_client.post(
        "/items/",
        json={
            "name": "Gaming Laptop",
            "price": 1500.0,
            "category_id": cat_id,
            "description": "High performance laptop",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Gaming Laptop"
    assert data["price"] == 1500.0
    assert data["category_id"] == cat_id


def test_user_cannot_delete_item(authorized_client):
    cat_res = authorized_client.post("/categories/", json={"name": "Tools"})
    cat_id = cat_res.json()["id"]

    item_res = authorized_client.post(
        "/items/",
        json={"name": "Hammer", "price": 25.0, "category_id": cat_id},
    )
    item_id = item_res.json()["id"]

    # کاربر عادی نباید بتواند حذف کند (403 Forbidden)
    del_res = authorized_client.delete(f"/items/{item_id}")
    assert del_res.status_code == 403


def test_admin_can_delete_item(authorized_client, admin_client):
    cat_res = authorized_client.post("/categories/", json={"name": "Books"})
    cat_id = cat_res.json()["id"]

    item_res = authorized_client.post(
        "/items/",
        json={"name": "Python Book", "price": 40.0, "category_id": cat_id},
    )
    item_id = item_res.json()["id"]

    # ادمین می‌تواند حذف کند (204 No Content)
    del_res = admin_client.delete(f"/items/{item_id}")
    assert del_res.status_code == 204

    # آیتم نباید دیگر وجود داشته باشد (404 Not Found)
    get_res = admin_client.get(f"/items/{item_id}")
    assert get_res.status_code == 404
