from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

def test_user_b_cannot_delete_user_a_task_404():
    password = "test123"

    # ---------- User A ----------
    email_a = f"userA_{uuid.uuid4().hex}@test.com"
    r = client.post("/users", json={"email": email_a, "password": password})
    assert r.status_code == 201

    login_a = client.post("/auth/login", json={"email": email_a, "password": password})
    assert login_a.status_code == 200
    token_a = login_a.json()["token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # User A creates a task
    create = client.post("/tasks", json={"title": "User A Task"}, headers=headers_a)
    assert create.status_code == 201
    task_id = create.json()["id"]

    # User B
    email_b = f"userB_{uuid.uuid4().hex}@test.com"
    r = client.post("/users", json={"email": email_b, "password": password})
    assert r.status_code == 201

    login_b = client.post("/auth/login", json={"email": email_b, "password": password})
    assert login_b.status_code == 200
    token_b = login_b.json()["token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    # User B tries to delete User A's task
    delete_attempt = client.delete(f"/tasks/{task_id}", headers=headers_b)
    assert delete_attempt.status_code == 404
    assert delete_attempt.json()["detail"] == "Task not found"

    list_a = client.get("/tasks", headers=headers_a)
    assert list_a.status_code == 200
    titles_a = [t["title"] for t in list_a.json()]
    assert "User A Task" in titles_a
