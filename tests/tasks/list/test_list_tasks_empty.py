from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)


def test_error_200_correct_credentials():
    email = f"hamzahosein{uuid.uuid4().hex}@gmail.com"
    payload_register = {"email": email, "password": "test123"}
    r = client.post("/users", json=payload_register)
    assert r.status_code == 201

    payload_login = {"email": email, "password": "test123"}
    r2 = client.post("/auth/login", json=payload_login)
    token = r2.json()["token"]
    assert r2.status_code == 200

    response = client.get("/tasks", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200

    tasks = response.json()
    assert len(tasks) == 0
