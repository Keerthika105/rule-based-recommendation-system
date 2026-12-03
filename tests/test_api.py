from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)
LOGS = open("data/sample_logs.txt").read()


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_analyze():
    r = client.post("/analyze", json={"logs": LOGS})
    assert r.status_code == 200
    assert r.json()["favorite_category"]["category"] == "electronics"


def test_recommend():
    r = client.post("/recommend", json={"logs": LOGS, "user": "alice"})
    assert "headphones" in r.json()["recommendations"]
