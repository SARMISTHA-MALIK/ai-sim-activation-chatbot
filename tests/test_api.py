"""Tests for API routes."""

import pytest
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_invalid_chat_request():
    """Test invalid chat request."""
    response = client.post(
        "/api/v1/chat",
        json={
            "message": "",
            "session_id": "",
        },
    )
    assert response.status_code == 422  # Validation error
