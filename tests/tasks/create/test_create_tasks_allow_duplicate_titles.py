from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_multiple_tasks_with_same_title_allowed():
    email = f"user_{uuid.uuid4().hex}@test.com"

    # Register
    r = client.post("/users", json={"email": email, "password": "test123"})
    assert r.status_code == 201

    # Login
    login = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login.status_code == 200
    token = login.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create first task
    r1 = client.post("/tasks", json={"title": "Same title"}, headers=headers)
    assert r1.status_code == 201

    # Create second task with same title
    r2 = client.post("/tasks", json={"title": "Same title"}, headers=headers)
    assert r2.status_code == 201

    # List tasks
    list_response = client.get("/tasks", headers=headers)
    assert list_response.status_code == 200

    tasks = list_response.json()
    titles = [t["title"] for t in tasks]

    # Both tasks should exist
    assert titles.count("Same title") == 2
