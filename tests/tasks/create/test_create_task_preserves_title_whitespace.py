from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_create_task_title_with_spaces_stored_as_is():
    email = f"user_{uuid.uuid4().hex}@test.com"
    password = "test123"

    client.post("/users", json={"email": email, "password": password})
    login = client.post("/auth/login", json={"email": email, "password": password})
    token = login.json()["token"]

    headers = {"Authorization": f"Bearer {token}"}

    title_with_spaces = "   Buy groceries   "

    r = client.post(
        "/tasks",
        json={"title": title_with_spaces},
        headers=headers
    )
    assert r.status_code == 201

    data = r.json()
    assert data["title"] == title_with_spaces
