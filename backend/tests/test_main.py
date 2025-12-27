import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_content_search():
    # Test content search endpoint
    response = client.get("/api/v1/content/search?q=test")
    assert response.status_code == 200

def test_simulations_list():
    # Test simulations list endpoint
    response = client.get("/api/v1/simulations")
    assert response.status_code == 200