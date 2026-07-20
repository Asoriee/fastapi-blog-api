def test_create_post(client, create_test_user):
    post_data = {"title": "Test Post", "content": "This is a test post content."}
    response = client.post(
        "/api/v1/posts/", json=post_data, headers=create_test_user["headers"]
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == post_data["title"]
    assert data["content"] == post_data["content"]
    assert "id" in data
    assert "created_at" in data


def test_create_post_unauthorized(client):
    post_data = {"title": "Unauthorized Post", "content": "Should not be created."}
    response = client.post("/api/v1/posts/", json=post_data)
    assert response.status_code == 401


def test_read_posts_empty(client):
    response = client.get("/api/v1/posts/")
    assert response.status_code == 200
    data = response.json()
    assert data["items"] == []
    assert data["total"] == 0
    assert data["page"] == 1
    assert data["pages"] == 0


def test_read_posts_with_data(client, create_test_user):
    for i in range(15):
        post_data = {"title": f"Post {i}", "content": f"Content {i}"}
        client.post(
            "/api/v1/posts/", json=post_data, headers=create_test_user["headers"]
        )
    response = client.get("/api/v1/posts/?page=1&size=10")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 10
    assert data["total"] == 15
    assert data["page"] == 1
    assert data["pages"] == 2
    response = client.get("/api/v1/posts/?page=2&size=10")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 5
    assert data["page"] == 2


def test_update_post(client, create_test_user):
    post_data = {"title": "Original Title", "content": "Original Content"}
    create_response = client.post(
        "/api/v1/posts/", json=post_data, headers=create_test_user["headers"]
    )
    post_id = create_response.json()["id"]
    update_data = {"title": "Updated Title", "content": "Updated Content"}
    response = client.put(
        f"/api/v1/posts/{post_id}",
        json=update_data,
        headers=create_test_user["headers"],
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["content"] == update_data["content"]


def test_delete_post(client, create_test_user):
    post_data = {"title": "To Delete", "content": "Will be deleted"}
    create_response = client.post(
        "/api/v1/posts/", json=post_data, headers=create_test_user["headers"]
    )
    post_id = create_response.json()["id"]
    response = client.delete(
        f"/api/v1/posts/{post_id}", headers=create_test_user["headers"]
    )
    assert response.status_code == 204
    response = client.get(f"/api/v1/posts/{post_id}")
    assert response.status_code == 404
