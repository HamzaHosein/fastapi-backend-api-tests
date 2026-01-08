import uuid

from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import Task


client = TestClient(app)

def test_update_user_task():
    email = f"hamzahosein{uuid.uuid4().hex}@gmail.com"
    register_response = client.post("users", json={"email": email, "password": "test123"})
    assert register_response.status_code == 201

    login_response = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login_response.status_code == 200

    token = login_response.json()["token"]
    add_task_response = client.post("/tasks", json={"title": "Task 1"}, headers={"Authorization": f"Bearer {token}"})
    assert add_task_response.status_code == 201
    task = add_task_response.json()
    task_id = task["id"]
    assert task["completed"] is False

    patch_true = client.patch(f"/tasks/{task_id}?completed=true", headers={"Authorization": f"Bearer {token}"})
    assert patch_true.status_code == 200
    updated = patch_true.json()
    assert updated["completed"] is True

















