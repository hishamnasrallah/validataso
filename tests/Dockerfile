FROM python:3.13.5-slim-bookworm

ARG TEST_TYPE=unit

ENV GRANIAN_LOG_LEVEL=debug \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app:/app/reflex \
    VIRTUAL_ENV=/app/.venv

ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"
ENV HYPOTHESIS_PROFILE=${TEST_TYPE}

COPY ./reflex /app
WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl unzip \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /app/test-results

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
COPY tests/${TEST_TYPE}/requirements.txt /app/tests/${TEST_TYPE}/

RUN uv venv .venv && \
    . .venv/bin/activate && \
    uv sync --frozen && \
    uv pip install --no-cache-dir -r /app/requirements.txt && \
    uv pip install --no-cache-dir -r /app/tests/${TEST_TYPE}/requirements.txt

RUN reflex --version

COPY tests/${TEST_TYPE}/ /app/tests/${TEST_TYPE}/
COPY pytest.ini /app/

EXPOSE 8000
EXPOSE 3000

COPY tests/unit/run_tests.sh /app/run_tests.sh
RUN chmod +x /app/run_tests.sh || true

CMD ["/bin/bash", "/app/run_tests.sh"]
