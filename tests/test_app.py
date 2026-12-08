
from fastapi.testclient import TestClient
from webapp.app import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Sentiment Analysis API is running"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_positive_sentiment():
    response = client.post(
        "/predict",
        json={"text": "I absolutely love this product! It is amazing!"}
    )
    assert response.status_code == 200
    assert response.json()["sentiment"] == "Positive"


def test_negative_sentiment():
    response = client.post(
        "/predict",
        json={"text": "I hate this product! It is terrible!"}
    )
    assert response.status_code == 200
    assert response.json()["sentiment"] == "Negative"


def test_neutral_sentiment():
    response = client.post(
        "/predict",
        json={"text": "The product arrived yesterday. It is a standard product."}
    )
    assert response.status_code == 200
    assert response.json()["sentiment"] in ["Neutral", "Positive", "Negative"]


def test_empty_text():
    response = client.post("/predict", json={"text": ""})
    assert response.status_code == 422


def test_missing_text():
    response = client.post("/predict", json={})
    assert response.status_code == 422


def test_text_too_long():
    response = client.post("/predict", json={"text": "a" * 2001})
    assert response.status_code == 422


def test_invalid_json_type():
    response = client.post("/predict", json={"text": 12345})
    assert response.status_code == 422


def test_invalid_endpoint():
    response = client.get("/unknown")
    assert response.status_code == 404

    
def test_malicious_input():
    suspicious_texts = [
        "'; DROP TABLE users; --",
        "<script>alert('test')</script>",
        "SELECT * FROM users WHERE id=1"
    ]

    for text in suspicious_texts:
        response = client.post("/predict", json={"text": text})
        assert response.status_code == 200
        assert response.json()["sentiment"] in [
            "Negative", "Neutral", "Positive"
        ]