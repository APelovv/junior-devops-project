import socket

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to my DevOps project!"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_instance():
    response = client.get("/instance")

    assert response.status_code == 200
    assert response.json() == {
        "hostname": socket.gethostname()
    }


def test_not_found():
    response = client.get("/nonexistent")

    assert response.status_code == 404


def test_removed_headers_endpoint():
    response = client.get("/headers")

    assert response.status_code == 404


def test_removed_slow_endpoint():
    response = client.get("/slow")

    assert response.status_code == 404

