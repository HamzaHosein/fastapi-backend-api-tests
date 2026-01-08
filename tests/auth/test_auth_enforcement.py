import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_tasks_401_no_authorization_header():
    r = client.get("/tasks")
    assert r.status_code == 401
    data = r.json()
    assert "detail" in data
    assert data["detail"] == "Missing or invalid Authorization header"


@pytest.mark.parametrize("bad_auth", ["Token abc.def.ghi", "Basic abc123", "Bearer", "Bearer   "])
def test_tasks_401_bad_auth_format(bad_auth):
    r = client.get("/tasks", headers={"Authorization": bad_auth})
    assert r.status_code == 401


@pytest.mark.parametrize("bad_token", ["Bearer invalidtoken", "Bearer this.is.fake", "Bearer 12345", ])
def test_tasks_401_bad_token_format(bad_token):
    r = client.get("/tasks", headers={"Authorization": bad_token})
    assert r.status_code == 401
