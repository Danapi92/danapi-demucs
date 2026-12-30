FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y ffmpeg libsndfile1 && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server_htdemucs.py .
CMD ["uvicorn", "server_htdemucs:app", "--host", "0g0.0.0", "--port", "10000"]
