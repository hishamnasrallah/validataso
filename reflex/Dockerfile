FROM python:3.13.5-slim-bookworm AS builder

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY pyproject.toml uv.lock ./

RUN uv venv .venv && \
    . .venv/bin/activate && \
    uv sync --frozen && \
    uv pip install reflex itsdangerous==2.2.0 email-validator

COPY . .

FROM python:3.13.5-slim-bookworm

ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV GRANIAN_LOG_LEVEL=info
ENV PATH="/app/.venv/bin:$PATH"
ENV VIRTUAL_ENV="/app/.venv"

WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    git \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app /app

RUN . .venv/bin/activate && \
    which reflex || uv pip install reflex && \
    python -c "import itsdangerous; print('itsdangerous imported successfully')" || uv pip install itsdangerous==2.2.0 && \
    python -c "import email_validator; print('email_validator imported successfully')" || uv pip install email-validator && \
    reflex --version

EXPOSE 8000
EXPOSE 3000

COPY --chmod=755 start.sh /app/start.sh

CMD ["/app/start.sh"]
