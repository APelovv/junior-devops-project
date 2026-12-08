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

def test_info():
    from app.config import APP_NAME, APP_ENV, APP_VERSION

    response = client.get("/info")

    assert response.status_code == 200
    assert response.json() == {
        "name": APP_NAME,
        "environment": APP_ENV,
        "version": APP_VERSION
    }


def test_dynamic_configuration():
    import os
    import subprocess
    import sys

    env = {
        **os.environ,
        "APP_NAME": "Test Application",
        "APP_ENV": "testing",
        "APP_VERSION": "9.9"
    }

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from app.config import APP_NAME, APP_ENV, APP_VERSION; "
            "print(APP_NAME, APP_ENV, APP_VERSION)"
        ],
        env=env,
        capture_output=True,
        text=True,
        check=True
    )

    assert result.stdout.strip() == "Test Application testing 9.9"


