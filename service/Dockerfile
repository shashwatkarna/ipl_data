FROM python:3.11-slim

WORKDIR /app

# system deps (kept minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
	build-essential git curl && rm -rf /var/lib/apt/lists/*

# copy and install python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy app code only
COPY service/ ./service
COPY scripts/ ./scripts

# Do NOT bake secrets into the image. Pass HF_TOKEN and MODEL_PATH at runtime.
# If you want to bake a local model into the image, uncomment the line below
# COPY outputs/sft /app/outputs/sft

ENV PORT=8000

EXPOSE 8000

CMD ["uvicorn", "service.app:app", "--host", "0.0.0.0", "--port", "8000"]
