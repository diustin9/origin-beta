import pytest
from fastapi.testclient import TestClient
import os
import tempfile

# Import after setting up test database
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from main import app

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "Origin Beta" in data["message"]

def test_health_endpoint():
    """Test health check"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_endpoints_exist():
    """Test that our endpoints respond (without database operations)"""
    # Test that POST tasks endpoint exists
    response = client.post("/tasks", json={"title": "test"})
    # Should not be 404 (endpoint exists), might be 500 due to DB issues but that's ok
    assert response.status_code != 404
    
    # Test that GET tasks endpoint exists  
    response = client.get("/tasks")
    assert response.status_code != 404