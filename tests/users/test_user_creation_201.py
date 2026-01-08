from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_create_user_returns_201_created():
    unique_email = f"hamza_{uuid.uuid4().hex}@example.com"

    payload = {
        "email": unique_email,
        "password": "test1234"
    }

    response = client.post("/users", json=payload)

    assert response.status_code == 201

    data = response.json()
    assert "id" in data
    assert isinstance(data["id"], int)
    assert data["email"] == unique_email
    assert "password" not in data
