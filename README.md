
# Continuous Delivery for Machine Learning Models

## 1. Project Overview

This project implements a sentiment analysis API using a pre-trained RoBERTa model in ONNX format.

The application receives text input and predicts whether the sentiment is:
- Positive
- Negative
- Neutral

The API is developed with FastAPI and uses ONNX Runtime for model inference.

## 2. Technologies Used

- Python 3.11
- FastAPI
- ONNX Runtime
- Hugging Face Transformers
- Docker
- Git and Git LFS
- GitHub Actions
- Pytest

## 3. Project Structure

```text
advanced-ml-cd/
├── .github/
│   └── workflows/
│       └── ci.yml
├── models/
│   ├── model.onnx
│   ├── config.json
│   ├── merges.txt
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   ├── special_tokens_map.json
│   └── vocab.json
├── tests/
│   ├── test_app.py
│   └── test_performance.py
├── webapp/
│   └── app.py
├── .dockerignore
├── .gitattributes
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## 4. Installation and Local Execution

Clone the repository:

```bash
git clone https://github.com/Maud20250/advanced-ml-cd.git
cd advanced-ml-cd
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install pytest httpx
```

Run the API:

```bash
python -m uvicorn webapp.app:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API welcome message |
| GET | /health | Health check |
| POST | /predict | Sentiment prediction |

Example prediction request:

```json
{
  "text": "I absolutely love this product!"
}
```

Example response:

```json
{
  "text": "I absolutely love this product!",
  "sentiment": "Positive",
  "confidence": 0.9924,
  "probabilities": {
    "Negative": 0.0023,
    "Neutral": 0.0053,
    "Positive": 0.9924
  }
}
```

## 6. Docker Containerization

Build the Docker image:

```bash
docker build -t sentiment-api:1.0 .
```

Run the container:

```bash
docker run -d --name sentiment-api -p 8000:8000 sentiment-api:1.0
```

Check running containers:

```bash
docker ps
```

View application logs:

```bash
docker logs sentiment-api
```

Stop the container:

```bash
docker stop sentiment-api
```

## 7. Automated Testing

The project includes automated tests using Pytest.

Run the tests:

```bash
python -m pytest -v
```

The test suite covers:
- API home endpoint
- Health endpoint
- Positive sentiment prediction
- Negative sentiment prediction
- Neutral sentiment endpoint
- Empty and missing input
- Text length validation
- Invalid input types
- Invalid endpoint
- Malicious input handling
- Prediction response performance

**GitHub Actions test result:**
- 12 tests passed
- Execution time: 1.60 seconds

## 8. Continuous Integration Pipeline

GitHub Actions automates the project validation process.

The workflow is triggered by:
- Push events to the main branch
- Pull requests targeting the main branch

The pipeline performs two jobs:

1. **Automated Tests:** Installs Python dependencies and runs the Pytest suite.
2. **Docker Build:** Builds the Docker image after the tests pass.

The Docker build job depends on the successful completion of the test job.

## 9. Model Information

The project uses an ONNX sentiment analysis model from the Hugging Face repository:

onnx-community/twitter-roberta-base-sentiment-ONNX

The ONNX model is stored in the `models/` directory and tracked using Git Large File Storage (Git LFS).

## 10. Author

**Maud20250**

GitHub Repository:

https://github.com/Maud20250/advanced-ml-cd
