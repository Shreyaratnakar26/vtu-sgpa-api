import pytest

from app import app, calculate_sgpa


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_endpoint(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "healthy"


def test_grades_endpoint(client):
    r = client.get("/grades")
    assert r.status_code == 200
    assert r.get_json()["O"] == 10


def test_sgpa_known_value():
    # (4*10 + 3*8 + 3*6) / 10 = 8.2
    value, credits = calculate_sgpa(
        [
            {"name": "A", "credits": 4, "grade": "O"},
            {"name": "B", "credits": 3, "grade": "A"},
            {"name": "C", "credits": 3, "grade": "B"},
        ]
    )
    assert value == 8.2
    assert credits == 10


def test_sgpa_endpoint_ok(client):
    r = client.post("/sgpa", json={"subjects": [{"name": "X", "credits": 4, "grade": "A+"}]})
    assert r.status_code == 200
    assert r.get_json()["sgpa"] == 9.0


def test_sgpa_rejects_bad_grade(client):
    r = client.post("/sgpa", json={"subjects": [{"name": "X", "credits": 4, "grade": "Z"}]})
    assert r.status_code == 400


def test_sgpa_rejects_empty(client):
    r = client.post("/sgpa", json={"subjects": []})
    assert r.status_code == 400
