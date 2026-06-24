
curl -X POST http://localhost:5000/predict \
  "context": "Docker is a platform that uses containers to package applications.",
  "question": "What does Docker use?"
}'

Link to Docker Image:
https://hub.docker.com/r/aniko030/qa-service

# QA Service Setup & Usage Guide

## Step 1: Build the Docker Image

Open your terminal and run:

```sh
docker build -t qa-service .
```

**Expected output:**

    Successfully tagged qa-service:latest

---

## Step 2: Run the Docker Container

Start the service with:

```sh
docker run -p 5000:5000 qa-service
```

**Expected output:**

    Running on http://0.0.0.0:5000

---

## Step 3: Test the Service

Send a test request using `curl`:

```sh
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "context": "Docker is a platform that uses containers to package applications.",
    "question": "What does Docker use?"
  }'
```

**Sample response:**

```json
{
  "answer": "containers",
  "score": 0.99,
  "start": 35,
  "end": 45
}
```

## Credit

This project uses the pretrained model distilbert-base-uncased-distilled-squad from Hugging Face. The model is based on BERT (Devlin et al., 2018) and DistilBERT (Sanh et al., 2019), fine-tuned on the Stanford Question Answering Dataset (SQuAD). The model was accessed via the Hugging Face Transformers library.


