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
