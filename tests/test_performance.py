
import time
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

    end_time = time.perf_counter()

    elapsed_time = end_time - start_time

    assert response.status_code == 200
    assert elapsed_time < 5.0

    print(f"\nPrediction response time: {elapsed_time:.4f} seconds")
