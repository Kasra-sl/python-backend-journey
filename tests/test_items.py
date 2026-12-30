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
    assert "owner_id" in data
    assert data["owner"] is not None
    assert "username" in data["owner"]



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


def test_pagination(authorized_client):
    for i in range(3):
        authorized_client.post("/items/", json={"name": f"Item {i}", "price": 10.0})

    response = authorized_client.get("/items/?limit=2&skip=0")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    response_skip = authorized_client.get("/items/?limit=2&skip=2")
    assert response_skip.status_code == 200
    assert len(response_skip.json()) == 1

def test_filter_by_price(authorized_client):
    authorized_client.post("/items/", json={"name": "Cheap", "price": 50.0})
    authorized_client.post("/items/", json={"name": "Medium", "price": 100.0})
    authorized_client.post("/items/", json={"name": "Expensive", "price": 200.0})

    response = authorized_client.get("/items/?min_price=70&max_price=150")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Medium"


def test_search_by_name(authorized_client):
    authorized_client.post("/items/", json={"name": "Gaming Mouse", "price":60.0})
    authorized_client.post("/items/", json={"name": "Office Keyboard", "price":40.0})

    response = authorized_client.get("/items/?search=mouse")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Gaming Mouse"


def test_item_owner_relationship(authorized_client):
    response = authorized_client.post(
        "/items/",
        json={"name": "Stand-alone Item", "price": 99.0},
    )
    assert response.status_code == 201
    data = response.json()

    assert data["owner_id"] is not None
    assert data["owner"]["id"] == data["owner_id"]
    assert "email" in data["owner"]
    assert "password" not in data["owner"]
    