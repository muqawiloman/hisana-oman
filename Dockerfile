FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY *.py *.html ./
RUN useradd -m appuser
USER appuser
ENV HISANA_AI_ENABLED=0 PYTHONUNBUFFERED=1
CMD ["sh","-c","exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8080}"]
