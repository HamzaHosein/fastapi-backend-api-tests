import uuid

from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import Task

client = TestClient(app)


def test_create_task_db_row_exists_with_correct_owner_and_title():
    email = f"hamzahosein{uuid.uuid4().hex}@gmail.com"
    register_response = client.post("/users", json={"email": email, "password": "test123"})
    assert register_response.status_code == 201
    login_response = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login_response.status_code == 200
    token = login_response.json()["token"]

    title = "My First Task"
    add_task_response = client.post("/tasks", json={"title": title}, headers={"Authorization": f"Bearer {token}"})
    assert add_task_response.status_code == 201

    data = add_task_response.json()
    task_id = data["id"]
    owner_id_from_response = data["owner_id"]

    db = SessionLocal()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        assert task is not None
        assert task.title == title
        assert task.owner_id == owner_id_from_response
    finally:
        db.close()





