def test_stats_empty(client):
    resp = client.get("/api/stats")
    assert resp.status_code == 400


def test_stats_one_value(client):
    resp = client.get("/api/stats?v=5")
    assert resp.status_code == 200
    assert resp.get_json()["variance"] == 0.0


def test_stats_many_values(client):
    resp = client.get("/api/stats?v=2&v=4&v=6")
    assert resp.status_code == 200
    assert resp.get_json()["count"] == 3
    assert resp.get_json()["mean"] == 4.0
