from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_create_tasks_fast_no_id_collisions():
    email = f"user_{uuid.uuid4().hex}@test.com"

    # Register + login
    r = client.post("/users", json={"email": email, "password": "test123"})
    assert r.status_code == 201

    login = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login.status_code == 200
    token = login.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create tasks rapidly
    n = 25
    created_ids = []

    for i in range(n):
        resp = client.post("/tasks", json={"title": f"Task {i}"}, headers=headers)
        assert resp.status_code == 201
        created_ids.append(resp.json()["id"])

    # Assert all IDs are unique (no collisions)
    assert len(created_ids) == n
    assert len(set(created_ids)) == n

    # Optional: confirm GET /tasks returns all tasks
    list_resp = client.get("/tasks", headers=headers)
    assert list_resp.status_code == 200
    tasks = list_resp.json()
    assert len(tasks) == n
