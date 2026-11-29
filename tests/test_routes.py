import pytest


def test_index(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.get_json()["message"] == "Hello from Flask CI demo"


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_divide_ok(client):
    resp = client.get("/api/divide?a=10&b=4")
    assert resp.status_code == 200
    assert resp.get_json()["result"] == 2.5


def test_divide_by_zero(client):
    resp = client.get("/api/divide?a=1&b=0")
    assert resp.status_code == 400
    assert "нуль" in resp.get_json()["error"]


@pytest.mark.parametrize("query", ["", "?a=1", "?a=x&b=2"])
def test_divide_bad_params(client, query):
    resp = client.get(f"/api/divide{query}")
    assert resp.status_code == 400
