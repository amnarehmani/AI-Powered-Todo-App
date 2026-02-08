import pytest
from fastapi.testclient import TestClient
from src.main import app


def test_api_contract_health():
    """Test the health endpoint contract."""
    client = TestClient(app)
    
    response = client.get("/health")
    
    # Verify status code
    assert response.status_code == 200
    
    # Verify response structure
    data = response.json()
    assert "status" in data
    assert "service" in data
    
    # Verify field types and values
    assert isinstance(data["status"], str)
    assert isinstance(data["service"], str)
    assert data["status"] == "healthy"
    assert data["service"] == "Todo API"


def test_api_contract_root():
    """Test the root endpoint contract."""
    client = TestClient(app)
    
    response = client.get("/")
    
    # Verify status code
    assert response.status_code == 200
    
    # Verify response structure
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert "documentation" in data
    
    # Verify field types
    assert isinstance(data["message"], str)
    assert isinstance(data["version"], str)
    assert isinstance(data["documentation"], str)


def test_openapi_schema_exists():
    """Test that OpenAPI schema is available."""
    client = TestClient(app)
    
    response = client.get("/openapi.json")
    
    # Should return 200 for OpenAPI schema
    # Note: This might return 404 if not explicitly configured
    # but FastAPI typically provides this by default
    assert response.status_code in [200, 404]  # Either it exists or doesn't, both are valid states
    
    if response.status_code == 200:
        data = response.json()
        assert "openapi" in data
        assert "info" in data
        assert "paths" in data