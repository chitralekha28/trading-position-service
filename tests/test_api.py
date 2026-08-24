from fastapi.testclient import TestClient

from position_service.main import app


client = TestClient(app)


def test_get_position():
    response = client.get("/position")

    assert response.status_code == 200

def test_post_event_updates_position():
    response = client.post(
        "/events",
        json={
            "event_id": "api-test-001",
            "symbol": "RELIANCE",
            "transaction_type": "BUY",
            "quantity": 100,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "status": "accepted"
    }

    response = client.get("/position")

    assert response.status_code == 200
    assert response.json()["RELIANCE"] == 100

def test_duplicate_event_is_ignored_by_api():
    first = client.post(
        "/events",
        json={
            "event_id": "api-test-duplicate",
            "symbol": "TCS",
            "transaction_type": "BUY",
            "quantity": 100,
        },
    )

    assert first.status_code == 200
    assert first.json() == {
        "status": "accepted"
    }

    second = client.post(
        "/events",
        json={
            "event_id": "api-test-duplicate",
            "symbol": "TCS",
            "transaction_type": "SELL",
            "quantity": 50,
        },
    )

    assert second.status_code == 200
    assert second.json() == {
        "status": "duplicate"
    }

    response = client.get("/position")

    assert response.json()["TCS"] == 100