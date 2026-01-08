import uuid
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_list_tasks_returns_only_users_tasks():
    # user1 register + login + add task
    email1 = f"hamzahosein{uuid.uuid4().hex}@test.com"
    register1 = client.post("/users", json={"email": email1, "password": "test123"})
    assert register1.status_code == 201
    login1 = client.post("/auth/login", json={"email": email1, "password": "test123"})
    assert login1.status_code == 200
    token1 = login1.json()["token"]
    addTask1 = client.post("/tasks", json={"title": "Item1"}, headers={"Authorization": f"Bearer {token1}"})
    task_id = addTask1.json()["id"]
    assert addTask1.status_code == 201

    # user2 register + login + add task
    email2 = f"hamzahosein{uuid.uuid4().hex}@test.com"
    register2 = client.post("/users", json={"email": email2, "password": "test123"})
    assert register2.status_code == 201
    login2 = client.post("/auth/login", json={"email": email2, "password": "test123"})
    assert login2.status_code == 200
    token2 = login2.json()["token"]
    addTask2 = client.post("/tasks", json={"title": "Item2"}, headers={"Authorization": f"Bearer {token2}"})
    assert addTask2.status_code == 201

    # User B tries to change user a
    response_delete = client.patch(f"/tasks/{task_id}?completed=true", headers={"Authorization": f"Bearer {token2}"})
    assert response_delete.status_code == 404
    assert response_delete.json()["detail"] == "Task not found"
