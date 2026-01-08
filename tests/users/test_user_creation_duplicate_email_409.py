from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)


def test_duplicate_email():
    email = "hamzahosein2@example.com"
    password = "test123"

    payload = {'email': email,
               'password': password}

    response = client.post("/users", json=payload)
    assert response.status_code == 201

    response2 = client.post("/users", json=payload)
    assert response2.status_code == 409
