# -- Stage 1: builder -------------------------------------------------------
FROM python:3.12-slim AS builder

WORKDIR /build
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir --prefix=/install -r requirements.txt

# -- Stage 2: runtime -------------------------------------------------------
FROM python:3.12-slim AS runtime

WORKDIR /app

COPY --from=builder /install /usr/local
COPY app/ ./app/
COPY seed.py ./seed.py
COPY data/ ./data/

EXPOSE 8000

RUN adduser --disabled-password --gecos "" appuser \
    && mkdir -p /app/data \
    && chown -R appuser:appuser /app

USER appuser

ENV DATABASE_URL=sqlite:////app/data/tasks.db

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

