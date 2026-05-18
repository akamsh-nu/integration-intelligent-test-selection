from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)

@pytest.mark.smoke
@pytest.mark.api("/users/")
def test_create_user():
    response = client.post("/users/", json={"name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert "id" in data

@pytest.mark.regression
@pytest.mark.api("/users/")
def test_get_users():
    client.post("/users/", json={"name": "Bob", "email": "bob@example.com"})
    response = client.get("/users/")
    assert response.status_code == 200
    assert len(response.json()) > 0
