from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health_Check")

    assert response.status_code == 200
    assert response.json() == {
        "healthy": 1, "running": "yes"
    }