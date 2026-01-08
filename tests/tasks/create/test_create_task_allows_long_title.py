from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_create_task_with_very_long_title_succeeds():
    email = f"user_{uuid.uuid4().hex}@test.com"
    password = "test123"

    client.post("/users", json={"email": email, "password": password})
    login = client.post("/auth/login", json={"email": email, "password": password})
    token = login.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    long_title = "A" * 5000

    r = client.post("/tasks", json={"title": long_title}, headers=headers)
    assert r.status_code == 201

    data = r.json()
    assert data["title"] == long_title
