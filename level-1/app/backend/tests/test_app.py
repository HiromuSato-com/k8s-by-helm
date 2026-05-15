import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health_returns_ok(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert data["service"] == "backend"


def test_hello_returns_pod_info(client):
    resp = client.get("/api/hello")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "message" in data
    assert "pod_name" in data
    assert "pod_namespace" in data
    assert "pod_ip" in data
    assert "node_name" in data


def test_hello_uses_env_fallback(client):
    for key in ["POD_NAME", "POD_NAMESPACE", "POD_IP", "NODE_NAME"]:
        os.environ.pop(key, None)
    resp = client.get("/api/hello")
    data = resp.get_json()
    assert data["pod_name"] == "local-dev"
    assert data["pod_namespace"] == "local"
    assert data["pod_ip"] == "127.0.0.1"
    assert data["node_name"] == "local-node"


def test_hello_uses_env_vars(client):
    os.environ["POD_NAME"] = "my-pod-abc"
    os.environ["POD_NAMESPACE"] = "production"
    os.environ["POD_IP"] = "10.0.0.1"
    os.environ["NODE_NAME"] = "ip-10-0-0-100"
    try:
        resp = client.get("/api/hello")
        data = resp.get_json()
        assert data["pod_name"] == "my-pod-abc"
        assert data["pod_namespace"] == "production"
        assert data["pod_ip"] == "10.0.0.1"
        assert data["node_name"] == "ip-10-0-0-100"
    finally:
        for key in ["POD_NAME", "POD_NAMESPACE", "POD_IP", "NODE_NAME"]:
            os.environ.pop(key, None)
