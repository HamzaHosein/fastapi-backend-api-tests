import uuid

from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_404_task_id_doesnt_exist():
    email = f"hamzahosein{uuid.uuid4().hex}@gmail.com"
    register_response = client.post("users", json={"email": email, "password": "test123"})
    assert register_response.status_code == 201

    login_response = client.post("/auth/login", json={"email": email, "password": "test123"})
    assert login_response.status_code == 200

    token = login_response.json()["token"]

    change_response = client.patch(f"/tasks/9999?completed=true", headers={"Authorization": f"Bearer {token}"})
    assert change_response.status_code == 404
    change_data = change_response.json()
    assert change_data["detail"] == "Task not found"




