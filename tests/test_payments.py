from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)

@pytest.mark.smoke
@pytest.mark.api("/payments/")
def test_create_payment():
    response = client.post("/payments/", json={"amount": 100, "currency": "USD"})
    assert response.status_code == 200
    data = response.json()
    assert data["amount"] == 100
    assert data["status"] == "processed"

@pytest.mark.regression
@pytest.mark.api("/payments/")
def test_get_payments():
    client.post("/payments/", json={"amount": 50, "currency": "EUR"})
    response = client.get("/payments/")
    assert response.status_code == 200
    assert len(response.json()) > 0
