from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_risk_score():
    payload = {
        "tx_id": "t1",
        "user_id": "u1",
        "amount": 1500,
        "currency": "CRC",
        "merchant": "online",
        "country": "CR",
        "channel": "web",
        "timestamp": "2026-02-02T07:28:47.868Z"
    }

    response = client.post("/risk/score", json=payload)

    assert response.status_code == 200
    assert "risk_score" in response.json()
    assert response.json()["risk_score"] >= 0
