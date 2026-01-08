import uuid

from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal
from app.models import Task

client = TestClient(app)


def test_list_tasks_returns_only_users_tasks():
    # user1
    email1 = {"email": f"hamzahosein1111@gmail.com", "password": "test123"}
    login_response1 = client.post("/auth/login", json=email1)
    assert login_response1.status_code == 200
    token1 = login_response1.json()["token"]

    title = "Item1"
    add_task_response = client.post("/tasks", json={"title": title}, headers={"Authorization": f"Bearer {token1}"})
    assert add_task_response.status_code == 201

    # user2
    email2 = {"email": f"hamzahosein1@gmail.com", "password": "test123"}
    login_response2 = client.post("/auth/login", json=email2)
    assert login_response2.status_code == 200
    token2 = login_response2.json()["token"]

    title = "Item2"
    add_task_response = client.post("/tasks", json={"title": title}, headers={"Authorization": f"Bearer {token2}"})
    assert add_task_response.status_code == 201

    # get tasks
    response = client.get("/tasks", headers={"Authorization": f"Bearer {token2}"})
    assert response.status_code == 200
    data = response.json()
    assert data[0]["title"] == "Item2"

    #test if user b can see items that user a created
    assert "Item1" not in data






