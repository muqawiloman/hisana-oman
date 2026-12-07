FROM ollama/ollama:0.11.10 AS ollama
FROM python:3.12-slim
COPY --from=ollama /bin/ollama /usr/local/bin/ollama
COPY --from=ollama /lib/ollama /lib/ollama
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY engine.py ai_engine.py app.py index.html test_engine.py test_ai_engine.py ./
RUN python -m unittest -v
RUN useradd -m appuser
USER appuser
ENV HISANA_AI_ENABLED=1 HISANA_MODEL=qwen2.5:0.5b OLLAMA_HOST=127.0.0.1:11434 OLLAMA_NUM_PARALLEL=1 OLLAMA_MAX_LOADED_MODELS=1
RUN ollama serve >/tmp/ollama-build.log 2>&1 & pid=$!; for i in $(seq 1 30); do ollama list >/dev/null 2>&1 && break; sleep 1; done; ollama pull qwen2.5:0.5b; rc=$?; kill "$pid"; exit "$rc"
CMD ["sh","-c","ollama serve & exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8080}"]
