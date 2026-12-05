from app.app import app


def test_home():
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200
        assert response.json["status"] == "running"


def test_health():
    with app.test_client() as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json["status"] == "healthy"


def test_not_found():
    with app.test_client() as client:
        response = client.get("/nonexistent")
        assert response.status_code == 404
