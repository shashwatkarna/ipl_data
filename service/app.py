from fastapi import FastAPI
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import os
import time
import logging

app = FastAPI()

# Load HF token from environment variable
HF_TOKEN = os.getenv("HF_TOKEN")

# Model path: private HF repo or local fallback
MODEL_PATH = os.getenv("MODEL_PATH", "outputs/sft")

print(f"Loading model from: {MODEL_PATH}")

# Load tokenizer and model (with HF token for private repos)
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, token=HF_TOKEN)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH, token=HF_TOKEN)

# log setup
logger = logging.getLogger("uvicorn.access")


@app.middleware("http")
async def add_process_time_header(request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    elapsed_ms = (time.perf_counter() - start) * 1000
    # Log latency (ms) with request info
    try:
        client_host = request.client.host
    except Exception:
        client_host = "-"
    logger.info(f"{client_host} - \"{request.method} {request.url.path}\" completed_in={elapsed_ms:.2f}ms")
    response.headers["X-Process-Time-ms"] = f"{elapsed_ms:.2f}"
    return response

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/readyz")
def ready():
    return {"ready": True}

# shared inference logic
def _generate_answer(question: str):
    inputs = tokenizer(question, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=50)
    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return answer


@app.post("/infer")
def infer_post(question: str):
    """Primary POST inference endpoint. Accepts `question` as query param."""
    answer = _generate_answer(question)
    return {"answer": answer}


@app.get("/infer")
def infer_get(question: str):
    """Convenience GET endpoint so the endpoint can be tested from a browser address bar."""
    answer = _generate_answer(question)
    return {"answer": answer}
