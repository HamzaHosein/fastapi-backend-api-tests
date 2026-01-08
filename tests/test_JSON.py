from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_returns_ok_and_json_content_type():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["content-type"].startswith("application/json")
