import os
import requests

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")

def test_server_is_up_health_smoke():
    r = requests.get(f"{BASE_URL}/health", timeout=2)

    assert r.status_code == 200
    assert r.headers.get("content-type", "").startswith("application/json")
    assert r.json() == {"status": "ok"}