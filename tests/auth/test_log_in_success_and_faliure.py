from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)


def test_error_200_correct_credentials():
    payload_register = {"email": "hamzahosein1@gmail.com", "password": "test123"}
    r = client.post("/users", json=payload_register)
    assert r.status_code == 201

    payload_login = {"email": "hamzahosein1@gmail.com", "password": "test123"}
    r2 = client.post("/auth/login", json=payload_login)
    assert r2.status_code == 200

    data = r2.json()
    assert "token" in data
    assert isinstance(data["token"], str)


def test_401_wrong_password():
    payload_login = {"email": "hamzahosein1111@gmail.com", "password": "wrong_password"}
    r = client.post("/auth/login", json=payload_login)
    assert r.status_code == 401
    data = r.json()
    assert "detail" in data
    assert data["detail"] == "Invalid credentials"


def test_401_unknown_email():
    payload_login = {"email": "hamzahosein1110@gmail.com", "password": "test123"}
    r = client.post("/auth/login", json=payload_login)
    assert r.status_code == 401
    data = r.json()
    assert "detail" in data
    assert data["detail"] == "Invalid credentials"
