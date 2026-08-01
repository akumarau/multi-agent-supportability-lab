from fastapi.testclient import TestClient

from supportgraph.api import app


def test_health() -> None:
    assert TestClient(app).get("/health").json() == {"status": "ok"}


def test_analyze() -> None:
    response = TestClient(app).post(
        "/analyze?mode=baseline",
        json={"repository": "public/repo", "number": 1, "title": "Crash", "body": "error"},
    )
    assert response.status_code == 200
    assert response.json()["category"] == "bug"
