from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)


def test_422_password_too_short():
    payload = {"email": f"hamza_{uuid.uuid4().hex}@example.com", "password": "123"}
    r = client.post("/users", json=payload)
    assert r.status_code == 422


def test_422_invalid_email_format():
    payload = {"email": "not-an-email", "password": "test123"}
    r = client.post("/users", json=payload)
    assert r.status_code == 422


def test_422_missing_password_field():
    payload = {"email": f"hamza_{uuid.uuid4().hex}@example.com"}
    r = client.post("/users", json=payload)
    assert r.status_code == 422


def test_422_missing_email_field():
    payload = {"password": "test123"}
    r = client.post("/users", json=payload)
    assert r.status_code == 422
