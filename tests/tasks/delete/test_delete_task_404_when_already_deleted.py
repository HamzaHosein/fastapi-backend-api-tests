from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_delete_task_404_when_already_deleted():
    password = "test123"
    email = f"user_{uuid.uuid4().hex}@test.com"

    # Register + login +create task
    r = client.post("/users", json={"email": email, "password": password})
    assert r.status_code == 201

    login = client.post("/auth/login", json={"email": email, "password": password})
    assert login.status_code == 200
    token = login.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    create = client.post("/tasks", json={"title": "Temp task"}, headers=headers)
    assert create.status_code == 201
    task_id = create.json()["id"]

    # First delete leading to success
    delete1 = client.delete(f"/tasks/{task_id}", headers=headers)
    assert delete1.status_code == 204

    # Second delete leading to error
    delete2 = client.delete(f"/tasks/{task_id}", headers=headers)
    assert delete2.status_code == 404
    assert delete2.json()["detail"] == "Task not found"
