from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import Task
import uuid

client = TestClient(app)


def test_patch_task_updates_completed_in_db():
    password = "test123"
    email = f"hamzahosein{uuid.uuid4().hex}@gmail.com"

    # Register + login
    r = client.post("/users", json={"email": email, "password": password})
    assert r.status_code == 201

    login = client.post("/auth/login", json={"email": email, "password": password})
    assert login.status_code == 200
    token = login.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create task (defaults to completed=False)
    create = client.post("/tasks", json={"title": "DB verify toggle"}, headers=headers)
    assert create.status_code == 201
    task_id = create.json()["id"]
    assert create.json()["completed"] is False

    # PATCH -> completed=true
    patch = client.patch(f"/tasks/{task_id}?completed=true", headers=headers)
    assert patch.status_code == 200
    assert patch.json()["completed"] is True

    # DB verification
    db = SessionLocal()
    try:
        task_in_db = db.query(Task).filter(Task.id == task_id).first()
        assert task_in_db is not None
        assert task_in_db.completed is True
    finally:
        db.close()
