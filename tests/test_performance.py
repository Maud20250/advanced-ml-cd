

import time
from concurrent.futures import ThreadPoolExecutor

from fastapi.testclient import TestClient
from webapp.app import app

client = TestClient(app)


def test_prediction_performance():
    text = "I really enjoy using this product. It works perfectly!"

    start_time = time.perf_counter()

    response = client.post(
        "/predict",
        json={"text": text}
    )

    elapsed_time = time.perf_counter() - start_time

    assert response.status_code == 200
    assert elapsed_time < 5.0

    print(f"\nPrediction response time: {elapsed_time:.4f} seconds")


def test_concurrent_predictions():
    texts = [
        "I love this product!",
        "This product is terrible.",
        "The product arrived yesterday.",
        "Excellent quality and service!",
        "I am disappointed with this purchase."
    ]

    def send_request(text):
        return client.post("/predict", json={"text": text})

    start_time = time.perf_counter()

    with ThreadPoolExecutor(max_workers=5) as executor:
        responses = list(executor.map(send_request, texts))

    elapsed_time = time.perf_counter() - start_time

    assert len(responses) == 5
    assert all(response.status_code == 200 for response in responses)

    print(f"\n5 concurrent predictions completed in {elapsed_time:.4f} seconds")
