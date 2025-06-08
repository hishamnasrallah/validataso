# reflex.dev builder image
FROM python:3.13-slim AS builder

# Set python variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Create virtual environment and install dependencies
RUN uv venv .venv && \
    . .venv/bin/activate && \
    uv sync --frozen && \
    uv pip install reflex itsdangerous==2.2.0 email-validator

# Copy application code
COPY . .

# Initialize Reflex app and export frontend
#RUN reflex export --frontend-only --no-zip  # Unused for backend-only

# reflex.dev production image
FROM python:3.13-slim

# Set python variables
ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV RX_ENV=prod
ENV GRANIAN_LOG_LEVEL=info
ENV PATH="/app/.venv/bin:$PATH"
ENV VIRTUAL_ENV="/app/.venv"

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Copy virtual environment and application from builder
COPY --from=builder /app/.venv /app/.venv
COPY --from=builder /app /app

# Ensure reflex and required dependencies are available
RUN . .venv/bin/activate && \
    which reflex || uv pip install reflex && \
    python -c "import itsdangerous; print('itsdangerous imported successfully')" || uv pip install itsdangerous==2.2.0 && \
    python -c "import email_validator; print('email_validator imported successfully')" || uv pip install email-validator && \
    reflex --version

EXPOSE 8000
EXPOSE 3000

# Copy and make executable startup script  
COPY --chmod=755 start.sh /app/start.sh

# Start Reflex with both frontend and backend
CMD ["/app/start.sh"]

