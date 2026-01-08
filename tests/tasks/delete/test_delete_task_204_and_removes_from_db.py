from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import Task
import uuid

client = TestClient(app)

def test_delete_task_204_and_removed_from_db():
    email = f"user_{uuid.uuid4().hex}@test.com"

    # Register + login + create task
    r = client.post("/users", json={"email": email, "password": "test123"})
    assert r.status_code == 201

    login = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login.status_code == 200
    token = login.json()["token"]
    headers = {"Authorization": f"Bearer {token}"}

    create = client.post("/tasks", json={"title": "Delete me"}, headers=headers)
    assert create.status_code == 201
    task_id = create.json()["id"]

    # Delete task
    delete = client.delete(f"/tasks/{task_id}", headers=headers)
    assert delete.status_code == 204
    assert delete.content == b""

    db = SessionLocal()
    try:
        task_in_db = db.query(Task).filter(Task.id == task_id).first()
        assert task_in_db is None
    finally:
        db.close()
