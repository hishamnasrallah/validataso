FROM python:3.13.5-slim-bookworm

ENV GRANIAN_LOG_LEVEL=info \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app:/app/reflex \
    VIRTUAL_ENV=/app/.venv \
    HYPOTHESIS_PROFILE=none

ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"

COPY pytest.ini ./reflex /app/
WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl unzip \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /app/test-results /app/tests/
COPY tests/unit/ /app/tests/unit
COPY tests/property/ /app/tests/property
COPY tests/integration/ /app/tests/integration

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

RUN uv venv .venv && \
    . .venv/bin/activate && \
    uv sync --frozen && \
    uv pip install --no-cache-dir -r /app/requirements.txt

RUN uv pip install --no-cache-dir -r /app/tests/unit/requirements.txt
RUN uv pip install --no-cache-dir -r /app/tests/property/requirements.txt
RUN uv pip install --no-cache-dir -r /app/tests/integration/requirements.txt

RUN reflex --version

EXPOSE 8000
EXPOSE 3000

CMD ["/bin/bash", "/app/start.sh"]