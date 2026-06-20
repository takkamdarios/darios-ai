"""FastAPI tests."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_api_root() -> None:
    response = client.get("/api")
    assert response.status_code == 200
    assert response.json()["name"] == "DARIOS AI"


def test_chat_endpoint() -> None:
    response = client.post("/api/chat", json={"message": "Hello Darios"})
    assert response.status_code == 200
    data = response.json()
    assert "reply" in data
    assert data["state"] == "completed"


def test_demo_mode() -> None:
    response = client.post("/api/chat/demo")
    assert response.status_code == 200
    assert "Welcome to DARIOS AI" in response.json()["reply"]


def test_security_high_risk() -> None:
    response = client.post(
        "/api/system/security/check",
        json={"command": "Remove-Item -Recurse -Force C:\\"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risky"] is True
    assert data["level"] == "high"


def test_privacy_bubble() -> None:
    response = client.get("/api/system/privacy")
    assert response.status_code == 200
    assert response.json()["privacy_mode"] == "Local"


def test_jira_intent_routing() -> None:
    response = client.post(
        "/api/chat",
        json={"message": "Create a Jira user story for login page"},
    )
    assert response.status_code == 200
    assert response.json()["character"] == "atlassian"
