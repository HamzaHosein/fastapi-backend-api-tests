import uuid

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_task_201_with_valid_token():
    email = f"hamzahosein{uuid.uuid4().hex}@test.com"
    register_response = client.post("/users", json={"email": email, "password": "test123"})
    assert register_response.status_code == 201
    login_response = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login_response.status_code == 200
    token = login_response.json()["token"]

    add_task_response = client.post("/tasks", json={"title": "My first task"}, headers={"Authorization": f"Bearer {token}"})
    assert add_task_response.status_code == 201

    data = add_task_response.json()

    assert "id" in data
    assert "title" in data
    assert "completed" in data
    assert "owner_id" in data

    assert data["title"] == "My first task"
    assert data["completed"] is False

    assert isinstance(data["id"], int)
    assert isinstance(data["owner_id"], int)


def test_create_task_201_with_missing_title():
    email = f"hamzahosein{uuid.uuid4().hex}@gmail.com"
    register_response = client.post("/users", json={"email": email, "password": "test123"})
    assert register_response.status_code == 201
    login_response = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login_response.status_code == 200
    token = login_response.json()["token"]

    missing_title_response = client.post("/tasks", json={}, headers={"Authorization": f"Bearer {token}"})
    assert missing_title_response.status_code == 422