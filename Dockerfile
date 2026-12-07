FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ai_engine.py engine.py app.py index.html test_engine.py test_ai_engine.py ./
RUN python -m unittest -v
RUN useradd -m appuser
USER appuser
CMD ["sh", "-c", "exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8080}"]
